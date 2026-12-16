# RAG_App

## Lab — Querying the GIA Course Materials

Create a RAG (Retrieval-Augmented Generation) application that answers questions from participants based on the GIA course materials located in the `data/` folder. The [GIA course materials for the Paris session (December 14–16, 2026)](data/GIA_Paris_14-16_decembre_2026.pdf) are included in the repository.

### 1. Defining the Requirements

In the Copilot chat within your Codespace, start with the following prompt:

> Apply the [besoin-vers-specification](.github/skills/besoin-vers-specification/SKILL.md) skill. I want to build a RAG application to query the GIA course materials (found in the `data/` folder) in French. Responses must cite the relevant page numbers and indicate when the materials do not contain the answer. Clarify my requirements by asking no more than five questions (including the final confirmation).

### 2. Development (Post-Validation)

> Read `specifications.md` and develop the application within this Codespace. Ensure that page numbers are preserved when chunking the PDF. Display the retrieved excerpts along with their references. Apply the [frontend-design](.github/skills/frontend-design/SKILL.md) skill to design the user interface. Document the dependencies, configuration, and instructions for running the application. If an API key is required, use a Codespaces secret.

### 3. Verifying the Responses

- Ask, "What is the title of the training course?" and verify the answer against page 1.
- Ask a question about RAG and compare the response with the cited passages.
- Ask for information that is not present in the document—for example, the lunch menu for the training course. Verify that the application correctly indicates that the information is missing, rather than fabricating an answer.
