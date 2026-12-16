const form = document.querySelector("#chat-form");
const questionInput = document.querySelector("#question");
const messages = document.querySelector("#messages");
const evidenceList = document.querySelector("#evidence-list");
const evidenceCount = document.querySelector("#evidence-count");
const submitButton = form.querySelector("button");

function addMessage(role, text, unsupported = false) {
  const article = document.createElement("article");
  article.className = `message ${role}${unsupported ? " unsupported" : ""}`;
  const paragraph = document.createElement("p");
  paragraph.textContent = text;
  article.appendChild(paragraph);
  messages.appendChild(article);
  messages.scrollTop = messages.scrollHeight;
  return article;
}

function escapeExcerpt(text) {
  const div = document.createElement("div");
  div.textContent = text;
  return div.innerHTML;
}

function renderEvidence(citations) {
  evidenceList.replaceChildren();
  const unique = new Map();
  citations.forEach((citation) => {
    if (!unique.has(citation.page)) {
      unique.set(citation.page, citation);
    }
  });

  const pages = [...unique.values()];
  evidenceCount.textContent = `${pages.length} ${pages.length === 1 ? "page" : "pages"}`;

  if (!pages.length) {
    evidenceList.innerHTML =
      '<p class="empty-evidence">Aucune référence trouvée pour cette réponse.</p>';
    return;
  }

  pages.forEach((citation) => {
    const article = document.createElement("article");
    article.className = "excerpt";

    const header = document.createElement("header");
    const link = document.createElement("a");
    link.className = "page-link";
    link.href = `/document.pdf#page=${citation.page}`;
    link.target = "_blank";
    link.rel = "noreferrer";
    link.textContent = `Page ${citation.page}`;

    const score = document.createElement("span");
    score.className = "score";
    score.textContent = `${Math.round(citation.score * 100)} %`;

    const text = document.createElement("p");
    text.textContent = citation.text;

    header.append(link, score);
    article.append(header, text);
    evidenceList.appendChild(article);
  });
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const question = questionInput.value.trim();
  if (!question) {
    return;
  }

  addMessage("user", question);
  questionInput.value = "";
  submitButton.disabled = true;
  const loading = addMessage("assistant loading", "Recherche dans le support...");

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question }),
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.error || "La recherche a échoué.");
    }

    loading.remove();
    addMessage("assistant", data.answer, !data.supported);
    renderEvidence(data.supported ? data.citations : []);
  } catch (error) {
    loading.remove();
    addMessage("assistant unsupported", error.message, true);
  } finally {
    submitButton.disabled = false;
    questionInput.focus();
  }
});
