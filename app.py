import os
from pathlib import Path

import pymupdf
from flask import Flask, jsonify, render_template, request, send_file, session
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


BASE_DIR = Path(__file__).resolve().parent
PDF_PATH = BASE_DIR / "data" / "GIA_Paris_14-16_decembre_2026.pdf"


def chunk_pdf(pdf_path: Path):
    chunks = []
    with pymupdf.open(pdf_path) as document:
        for page_number in range(1, document.page_count + 1):
            text = " ".join(document[page_number - 1].get_text("text").split())
            if not text:
                continue

            step = 900
            overlap = 180
            start = 0
            chunk_index = 0
            while start < len(text):
                chunk = text[start : start + step]
                if chunk.strip():
                    chunks.append(
                        {
                            "page": page_number,
                            "chunk_index": chunk_index,
                            "text": chunk,
                        }
                    )
                    chunk_index += 1
                start += step - overlap
    return chunks


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get(
        "FLASK_SECRET_KEY", "dev-only-change-this-secret"
    )
    app.config["PDF_PATH"] = PDF_PATH

    chunks = chunk_pdf(app.config["PDF_PATH"])
    vectorizer = TfidfVectorizer(
        lowercase=True,
        strip_accents="unicode",
        ngram_range=(1, 2),
        max_features=20000,
    )
    chunk_matrix = vectorizer.fit_transform(chunk["text"] for chunk in chunks)

    def retrieve(query, limit=4):
        query_matrix = vectorizer.transform([query])
        scores = cosine_similarity(query_matrix, chunk_matrix)[0]
        ranked = sorted(
            zip(scores, chunks),
            key=lambda item: item[0],
            reverse=True,
        )

        results = []
        seen_pages = set()
        for score, chunk in ranked:
            if chunk["page"] in seen_pages:
                continue
            seen_pages.add(chunk["page"])
            results.append(
                {
                    "page": chunk["page"],
                    "text": chunk["text"],
                    "score": float(score),
                }
            )
            if len(results) == limit:
                break
        return results

    def generate_answer(question, results):
        context = "\n\n".join(
            f"[Page {item['page']}]\n{item['text']}" for item in results
        )
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            strongest = results[0] if results else None
            if not strongest:
                return (
                    "Le support GIA ne permet pas de répondre à cette question.",
                    False,
                )
            excerpt = strongest["text"]
            if len(excerpt) > 700:
                excerpt = excerpt[:697].rstrip() + "..."
            return (
                "Le support contient les passages ci-dessous qui semblent liés "
                "à votre question. Aucun service de formulation n’est configuré "
                "dans ce Codespace :\n\n"
                f"{excerpt}",
                True,
            )

        try:
            from openai import OpenAI

            client = OpenAI(api_key=api_key)
            model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
            history = session.get("history", [])[-4:]
            messages = [
                {
                    "role": "system",
                    "content": (
                        "Tu es un assistant de recherche documentaire en français. "
                        "Réponds uniquement à partir du contexte fourni. Cites les "
                        "pages utilisées sous la forme « Page X ». Si le contexte "
                        "ne permet pas de répondre, écris exactement : "
                        "« Le support GIA ne permet pas de répondre à cette question. » "
                        "Ne cite aucune page en dehors du contexte."
                    ),
                }
            ]
            for exchange in history:
                messages.append(
                    {"role": "user", "content": exchange["question"]}
                )
                messages.append(
                    {"role": "assistant", "content": exchange["answer"]}
                )
            messages.append(
                {
                    "role": "user",
                    "content": f"Question : {question}\n\nContexte :\n{context}",
                }
            )
            response = client.chat.completions.create(
                model=model,
                temperature=0,
                messages=messages,
            )
            answer = response.choices[0].message.content.strip()
            answer_is_supported = "ne permet pas de répondre" not in answer.lower()
            return answer, answer_is_supported
        except Exception as exc:
            app.logger.exception("OpenAI request failed")
            return (
                "Le support GIA ne permet pas de répondre à cette question "
                "pour l'instant. Le service de formulation est temporairement indisponible.",
                False,
            )

    @app.get("/")
    def index():
        return render_template(
            "index.html",
            ai_configured=bool(os.environ.get("OPENAI_API_KEY")),
        )

    @app.get("/document.pdf")
    def document_pdf():
        return send_file(app.config["PDF_PATH"], mimetype="application/pdf")

    @app.get("/api/health")
    def health():
        return jsonify(
            {
                "status": "ok",
                "pages_indexed": len({chunk["page"] for chunk in chunks}),
                "chunks": len(chunks),
                "ai_configured": bool(os.environ.get("OPENAI_API_KEY")),
            }
        )

    @app.post("/api/chat")
    def chat():
        payload = request.get_json(silent=True) or {}
        question = str(payload.get("question", "")).strip()
        if not question:
            return jsonify({"error": "Posez une question."}), 400
        if len(question) > 2000:
            return jsonify({"error": "La question dépasse 2000 caractères."}), 400

        history = session.get("history", [])
        prior_question = history[-1]["question"] if history else ""
        contextual_query = f"{prior_question} {question}".strip()
        results = retrieve(contextual_query)
        strongest_score = results[0]["score"] if results else 0
        stopwords = {
            "avec", "avec", "dans", "des", "du", "est", "les", "pour",
            "quel", "quelle", "quels", "quelles", "que", "quoi", "sur",
            "une", "un", "le", "la", "de", "et", "au", "aux", "ce",
            "ces", "cette", "comment", "qui",
        }
        terms = [
            term.lower()
            for term in "".join(
                character if character.isalnum() or character.isspace() else " "
                for character in question
            ).split()
            if len(term) >= 4 and term not in stopwords
        ]
        top_text = results[0]["text"].lower() if results else ""
        matched_terms = sum(term in top_text for term in terms)
        relevant = (
            (len(terms) >= 2 and matched_terms >= 2)
            or (strongest_score >= 0.35)
            or (len(terms) == 1 and strongest_score >= 0.12)
        )
        if strongest_score < 0.08 or not relevant:
            answer = "Le support GIA ne permet pas de répondre à cette question."
            supported = False
            citations = []
        else:
            answer, supported = generate_answer(question, results)
            citations = (
                [{"page": item["page"], "text": item["text"], "score": item["score"]}
                 for item in results]
            )
            citations = list(citations)

        exchange_history = session.get("history", [])
        exchange_history.append({"question": question, "answer": answer})
        session["history"] = exchange_history[-6:]

        return jsonify(
            {
                "answer": answer,
                "supported": supported,
                "citations": citations,
            }
        )

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=True)
