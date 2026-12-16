# RAG GIA

Application web de recherche documentaire en français sur le support GIA `data/GIA_Paris_14-16_decembre_2026.pdf`.

## Fonctionnalités

- Découpage du PDF avec conservation du numéro de page.
- Recherche locale TF-IDF sans clé API.
- Affichage des extraits retrouvés et ouverture directe de la page PDF correspondante.
- Formulation optionnelle en français avec OpenAI.
- Réponse explicite lorsque le support ne permet pas de répondre.
- Interface responsive adaptée aux navigateurs.

## Dépendances

Installer Python 3.11 ou supérieur.

```bash
python -m pip install -r requirements.txt
```

## Configuration

La recherche locale fonctionne sans clé.

Pour activer une réponse formulée avec OpenAI, ajoutez `OPENAI_API_KEY` comme secret Codespaces, puis redémarrez le terminal ou redémarrez l’application :

```bash
export OPENAI_API_KEY="${OPENAI_API_KEY}"
export OPENAI_MODEL="gpt-4o-mini"
export FLASK_SECRET_KEY="une-valeur-aleatoire"
```

Dans Codespaces, utilisez `GitHub Codespaces > Secrets` ou le gestionnaire de secrets de l’espace pour créer `OPENAI_API_KEY`. Ne placez pas la clé dans le dépôt. Copier `.env.example` n’est pas nécessaire : l’application lit les variables d’environnement directement.

## Lancement

```bash
python app.py
```

Ouvrez ensuite `http://localhost:5000`.

Pour vérifier l’index :

```bash
curl http://localhost:5000/api/health
```

Pour lancer les tests :

```bash
python -m pytest -q
```
