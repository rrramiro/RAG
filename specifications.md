# Spécifications fonctionnelles

**Statut : périmètre validé**

## Objectif et périmètre

L’application permet à des clients de poser en français des questions sur le support GIA fourni dans le dossier `data`.

Le résultat attendu est une réponse formulée en français à partir du contenu du support. Chaque réponse doit permettre à l’utilisateur d’identifier les pages du support ayant été utilisées. Lorsque le support ne fournit pas une base suffisante, l’application doit indiquer explicitement qu’elle ne peut pas répondre plutôt que produire une réponse non étayée.

**Source connue :** `data/GIA_Paris_14-16_decembre_2026.pdf`.

**Utilisateurs :** clients recherchant eux-mêmes une information.

**Exclusions expressement retenues :** aucune exclusion fonctionnelle supplémentaire n’a été validée.

**Points non décidés :** technologie, hébergement, authentification, identité visuelle, design détaillé et éventuelles mesures de performance.

## Parcours utilisateur

1. Le client ouvre l’application depuis un navigateur.
2. Le client saisit une question en français.
3. L’application analyse sa question à partir du support GIA disponible.
4. L’application affiche une réponse en français.
5. L’application affiche les références aux pages du support utilisées.
6. Le client peut poser une question complémentaire ; l’application conserve le contexte des échanges précédents de la conversation.
7. Si le support ne permet pas de répondre, l’application affiche clairement une indication selon laquelle la réponse n’est pas disponible dans les documents fournis.

## Exigences et critères d’acceptation

### F-01 — Rechercher une réponse dans le support GIA

**Comportement :** l’application accepte une question écrite en français et produit une réponse fondée sur le contenu du support GIA.

**Critères :**

- Étant donnée une question dont la réponse figure dans le support GIA, lorsque le client l’envoie, alors l’application affiche une réponse en français.
- Étant donnée une question hors sujet ou portant sur une information absente du support GIA, lorsque le client l’envoie, alors l’application indique que le support ne permet pas de répondre.
- Étant donnée une question ambiguë, lorsque le client l’envoie, alors l’application peut demander une précision utile au lieu de déduire une réponse non étayée.

### F-02 — Citer les pages utilisées

**Comportement :** chaque réponse fondée sur le support associe explicitement ses affirmations aux pages du PDF ayant permis de les établir.

**Critères :**

- Étant donnée une réponse fondée sur une ou plusieurs pages du support, lorsque l’application affiche cette réponse, alors elle affiche les numéros de page correspondants.
- Étant donnée une réponse qui combine plusieurs informations du support, lorsque l’application affiche cette réponse, alors les références identifient les pages correspondant à ces informations.
- Étant donnée une question pour laquelle aucune page ne fournit une réponse suffisante, lorsque l’application affiche son résultat, alors elle n’affiche aucune citation comme preuve d’une réponse affirmative.

**Proposition d’interface :** afficher le numéro de page sous la forme « Page X » et permettre d’ouvrir ou d’inspecter la page référencée. Cette proposition reste à valider.

### F-03 — Signaler l’absence d’une réponse supportée

**Comportement :** l’application ne présente pas comme étayée une information absente du support.

**Critères :**

- Étant donnée une question dont aucune page du support ne traite, lorsque le client l’envoie, alors l’application affiche explicitement que le support ne permet pas de répondre.
- Étant donnée une question dont une partie seulement est documentée, lorsque le client l’envoie, alors l’application fournit uniquement la partie documentée et signale clairement l’absence d’information sur le reste.
- Étant donné que le support ne permet pas de répondre, lorsque l’application affiche son résultat, alors elle ne formule aucune réponse affirmative présentée comme issue du support.

**Proposition de formulation :** « Le support GIA ne permet pas de répondre avec certitude à cette question. » Cette formulation reste à valider.

### F-04 — Conserver le contexte de la conversation

**Comportement :** la conversation conserve les questions et réponses précédentes de la session courante afin d’interpréter les demandes complémentaires.

**Critères :**

- Étant donnée une conversation contenant une question précédente, lorsque le client pose une question faisant référence à cette conversation, alors l’application tient compte du contexte précédent.
- Étant donnée une nouvelle conversation, lorsque le client pose une première question, alors l’application traite cette question sans dépendre d’une conversation antérieure.
- Étant donné un échange précédent, lorsque le client demande une nouvelle information indépendante, alors l’application répond à partir du support sans attribuer au nouveau sujet une référence incompatible avec son contenu.

### F-05 — Fournir l’accès depuis un navigateur

**Comportement :** les clients accèdent à l’application par une interface web de type chat.

**Critères :**

- Étant donné un navigateur connecté à l’application, lorsque le client ouvre son adresse, alors l’interface de chat est accessible.
- Étant donnée une question saisie dans le champ prévu, lorsque le client la transmet, alors l’application affiche une réponse ou le message d’absence d’information.
- Étant donné que l’application affiche une réponse, lorsque le client consulte l’écran, alors il voit la réponse en français et ses références aux pages du support.

## Données et contraintes

### Entrées

- Questions et demandes complémentaires saisies par les clients en français.
- Contenu du fichier PDF `data/GIA_Paris_14-16_decembre_2026.pdf`.

### Sorties

- Réponse en français.
- Références aux pages du PDF utilisées.
- Message explicite lorsque le support ne permet pas de répondre.

### Contraintes connues

- Les réponses doivent être exploitées comme des réponses issues du support GIA, et non comme des connaissances générales non justifiées.
- La navigation et l’utilisation principale doivent être accessibles depuis un navigateur.
- Une conversation doit conserver son contexte sur les échanges successifs.
- Les citations doivent correspondre aux pages du PDF.
- La première version n’a pas fait l’objet de décisions concernant la technologie, l’hébergement, l’authentification ou les mesures de performance.

## Points à préciser

| Point | Impact | Décision restante |
| --- | --- | --- |
| Format exact des références de pages | Empêche uniquement de figer un rendu précis des citations. | Proposition : « Page X » dans la réponse. |
| Formulation exacte du message d’absence d’information | Empêche uniquement de figer le texte de la variante. | Proposition : « Le support GIA ne permet pas de répondre avec certitude à cette question. » |
| Authentification ou accès public | Pourrait modifier le déploiement et la gestion des utilisateurs. | Non décidé. |
| Hébergement et intégration avec un site existant | Pourrait modifier les modalités d’intégration sans changer le parcours métier. | Non décidé. |
| Mesures de performance | Empêche de définir des seuils observables de temps de réponse. | Non décidé ; aucune valeur n’est inventée. |
