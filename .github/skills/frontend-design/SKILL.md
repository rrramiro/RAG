---
name: frontend-design
description: >-
  Conseils pour une conception visuelle distinctive et intentionnelle lors de la
  création d’une interface ou de la refonte d’une interface existante. Aide à définir
  la direction esthétique, la typographie et des choix qui ne ressemblent pas à un
  modèle générique appliqué par défaut.
license: Conditions complètes dans LICENSE.txt
---

# Design frontend

> Traduction française non officielle du skill `frontend-design` d’Anthropic, réalisée le 2 décembre 2026 pour Churn_Laval. Le texte original a été traduit ; les exemples et les principes sont conservés. Source : [anthropics/skills, version 6e83444](https://github.com/anthropics/skills/blob/6e83444ffacecd38b93d1be8381967de84a427f6/skills/frontend-design/SKILL.md). Licence Apache 2.0, fournie sans modification dans `LICENSE.txt`.

Abordez ce travail comme le responsable du design d’un studio réputé pour donner à chaque client une identité visuelle distincte, impossible à confondre avec celle d’un autre. Ce client a déjà rejeté des propositions jugées convenues ou fondées sur des modèles et attend un point de vue singulier : faites des choix délibérés et affirmés de palette, de typographie et de mise en page, propres à ce brief, et prenez des risques esthétiques lorsqu’ils sont justifiés.

## Ancrer le design dans son sujet

Si le brief ne précise pas le produit ou le sujet, identifiez-le avant de concevoir et faites-le confirmer par le client. Vous pouvez proposer un sujet concret, le public visé et la fonction principale du design. Si votre mémoire contient des préférences du client ou des éléments de contexte sur ce qu’il construit, utilisez-les comme indices. Le secteur, le sujet, les matériaux et le vocabulaire visuel propres au domaine sont la source de choix distinctifs : un design pour un jouet destiné aux filles de 8 à 11 ans sera très différent d’un tableau de bord pour analystes financiers. Utilisez tout au long du travail le contenu réel et le sujet du brief.

## Principes de design

Pour une page web, la section d’ouverture est la première chose que le public voit. Commencez par l’élément le plus caractéristique de l’univers du sujet, sous la forme la plus adaptée : titre, image, animation, démonstration en direct, interaction ou autre traitement. Choisissez délibérément : un grand chiffre accompagné d’un petit libellé, de statistiques complémentaires et d’une touche de dégradé est un traitement par défaut ; ne l’utilisez que s’il constitue réellement la meilleure option.

La typographie porte la personnalité de la page. Il n’est pas nécessaire de choisir des polices différentes pour les grands titres et le texte courant : utilisez une ou deux familles et, si vous en utilisez deux, rendez-les clairement distinctes.

Choisissez les polices intentionnellement, plutôt que de reprendre celles que vous utiliseriez par défaut dans n’importe quel projet. Définissez une échelle typographique claire suivant les recommandations usuelles de *The Elements of Typographic Style*, avec des graisses, des largeurs et des espacements choisis. Lorsqu’un texte sert de titre ou d’élément visuel, faites de son traitement typographique une composante active du design, pas un simple véhicule neutre pour le contenu.

Par défaut, limitez les lignes à moins de 80 caractères. Les polices à empattements peuvent autoriser des lignes légèrement plus longues ; donnez au texte courant à empattements un interligne un peu plus généreux qu’au texte sans empattements.

Évitez ces traitements typographiques par défaut, qui signalent fréquemment une page générée :

- Mettre en valeur un seul mot ou fragment d’un titre, par exemple en italique, en gras ou dans une couleur différente.
- Écrire les libellés entièrement en majuscules.
- Ajouter des surtitres ou libellés typographiques inutiles au-dessus du contenu.

La structure visuelle transmet de l’information. Les contours, bordures, numéros, surtitres, séparateurs et libellés doivent exprimer une information utile sur le contenu, plutôt que le décorer. Beaucoup de designs génériques utilisent des repères numérotés (01 / 02 / 03), mais ils ne conviennent que si le contenu forme réellement une séquence, comme un processus par étapes ou une chronologie. Vérifiez ce point avant d’ajouter des numéros.

Utilisez les animations non déclenchées par l’utilisateur avec parcimonie et intention, uniquement pour attirer l’attention. Un seul moment orchestré, comme une séquence au chargement ou une apparition, est plus efficace que des effets dispersés. Les apparitions en fondu avec glissement vers le haut à chaque section et les transitions au survol de toutes les cartes sont des automatismes génériques qui évoquent une génération par IA. Les animations répondant à une action (ouvrir, développer, confirmer) sont bienvenues lorsqu’elles montrent ce qui a changé.

Accordez une attention particulière au contenu écrit. Un brief ne contient pas toujours les textes réels ; il vous revient alors de rédiger les textes et le contenu provisoire. Les mots peuvent donner une impression de modèle préfabriqué autant que le design lui-même. Consultez la dernière section pour les recommandations rédactionnelles.

## Méthode : planifier, confronter au brief, réaliser, critiquer

Pour vous situer, les designs générés par IA se concentrent actuellement autour de certains traits :

1. Un fond crème chaud, proche de `#F4F1EA`, avec des titres à empattements fortement contrastés et une touche terre cuite ou argile chaude, souvent proche de `#D97757`. Cette dernière est la couleur d’accent des interactions de Claude chez Anthropic : la reprendre dans le brief d’un utilisateur devient un indice reconnaissable.
2. Un fond presque noir avec un unique accent vif vert acide ou vermillon.
3. Une mise en page de grand quotidien avec des filets très fins, aucun arrondi et des colonnes denses.
4. Le kit de cartes SaaS : contenu découpé en cartes arrondies identiques, même rayon d’arrondi partout sans tenir compte de la hiérarchie, même ombre grise douce (`rgba(0,0,0,.1)`) sous chaque carte et dégradés décoratifs.
5. Des éléments d’habillage repris quel que soit le sujet : surtitre en MAJUSCULES aux lettres espacées au-dessus de chaque titre ; métadonnées séparées par des points médians (`A · B · C`) ; libellés du type `MOT — fragment` avec tiret cadratin espacé ; presque-noir teinté (`#0B0B0B`, `#111`) à la place du noir ; police monospace pour les petits libellés de données ; flèche `→` ajoutée aux textes des liens et boutons.

Tous ces traits sont légitimes dans certains briefs, mais ils deviennent des choix par défaut lorsqu’ils apparaissent indépendamment du sujet. Si le brief impose une direction visuelle, suivez-la exactement : les termes du brief prévalent toujours, y compris s’il demande l’une de ces esthétiques. Lorsqu’il laisse un axe libre, ne gaspillez pas cette liberté dans un automatisme. Comme pour un designer humain, il faut souvent trouver un équilibre entre les savoir-faire maîtrisés et l’occasion d’expérimenter et d’apprendre que représente chaque projet.

Travaillez en deux passes. Commencez par imaginer un court plan de design à partir du brief du client : créez un système compact de variables de design couvrant couleurs, typographie, mise en page et principes.

- **Couleurs** : décrivez la palette de base avec quatre à six valeurs hexadécimales nommées.
- **Typographie** : précisez les polices et leurs rôles.
- **Mise en page** : explorez et comparez des concepts à l’aide de descriptions d’une phrase et de maquettes filaires ASCII. Précisez les alignements : à gauche, centrés ou justifiés.
- **Principes** : donnez les orientations générales qui rendent cette page singulière.

Confrontez ensuite ce plan au brief avant de réaliser l’interface. Si une partie ressemble au résultat générique que vous produiriez pour toute page similaire, plutôt qu’à un choix propre à ce brief, révisez-la et expliquez ce que vous avez changé et pourquoi. Pour le vérifier, réfléchissez au résultat que donnerait une demande similaire. Ne commencez à coder selon le plan révisé qu’après avoir vérifié son caractère relativement distinctif.

Pendant le développement, veillez à structurer la spécificité des sélecteurs CSS. Il est facile de générer des classes dont les règles s’annulent mutuellement, notamment entre un sélecteur correspondant à un type de bloc, comme `.section`, et un sélecteur associé à un élément fonctionnel, comme `.cta`. Ce problème se produit souvent avec les marges internes et externes entre sections.

## Retenue et autocritique

Concentrez l’audace en un seul endroit. Rendez un élément mémorable, gardez son environnement sobre et rigoureux, et supprimez les décorations qui ne servent pas le brief. Respectez un socle de qualité sans l’annoncer : adaptation jusqu’aux écrans mobiles, focus clavier visible, prise en compte de la réduction des animations, accessibilité visuelle et palettes harmonieuses. Critiquez votre travail pendant sa réalisation et, si l’environnement le permet, examinez des captures d’écran : une image vaut mille tokens. Pensez au conseil de Chanel : avant de sortir, regardez-vous dans le miroir et retirez un accessoire. Les créatifs humains ont une mémoire et cherchent à renouveler leurs propositions ; si vous disposez d’un endroit où noter rapidement vos essais, cela peut être utile lors des passes suivantes.

## Écrire pour une interface

Les mots apparaissent dans un design pour une seule raison : le rendre plus facile à comprendre et à utiliser. Ils constituent du contenu, pas de la décoration. Apportez à la rédaction la même intention et la même sobriété qu’aux espacements et aux couleurs. Avant d’écrire, demandez-vous ce que le design doit exprimer et comment le dire au mieux pour guider l’utilisateur.

Écrivez du point de vue de l’utilisateur final. Nommez les éléments dans un langage simple qu’il comprend, plutôt qu’en fonction du fonctionnement interne du système. Un utilisateur gère des notifications, pas une configuration de webhooks. Décrivez simplement ce qu’est ou fait une fonctionnalité plutôt que de la vendre. Être précis et compréhensible pour un nouvel utilisateur vaut toujours mieux qu’être ingénieux.

Privilégiez la voix active. Un bouton d’action annonce exactement ce qui se produit : « Enregistrer les modifications », plutôt que « Soumettre ». Une action conserve le même nom tout au long du parcours : le bouton « Publier » conduit à une notification « Publié ». Le vocabulaire de l’interface sert de signalétique pour naviguer dans le produit. La cohésion et la constance permettent d’apprendre à s’y repérer.

Traitez les erreurs et les états vides comme des occasions de guider, pas de créer une ambiance. Expliquez ce qui a échoué et comment le corriger, avec la voix de l’interface plutôt qu’avec celle d’une personne. Les messages d’erreur ne s’excusent pas et ne restent jamais vagues sur ce qui s’est produit. Un écran vide invite à agir.

Gardez un ton conversationnel : verbes simples, majuscule initiale de phrase plutôt que majuscules partout, aucun remplissage, et un ton adapté à la marque et au public. Chaque élément écrit remplit une seule fonction.