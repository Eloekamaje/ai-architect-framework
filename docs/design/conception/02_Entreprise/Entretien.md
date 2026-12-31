# Recueillir les décisions et les solutions déjà en place

> **Laboratoire historique.** Les commandes illustrent une expérience antérieure. La revue 6B se déroule sur dossier, sans exécution.

**Atelier v0.8.2 · Entretien commun à tous les mandats**

## Avant de concevoir

Commencer par la décision à prendre. Chercher dans les pièces autorisées ce qui est déjà imposé, disponible ou déployé. Résumer les faits acquis et poser au maximum trois questions qui pourraient changer l’architecture. Une réponse peut porter sur une solution complète, une API, une plateforme, une décision d’hébergement ou un standard. Utiliser les mots de l’interlocuteur. Ne demander aucun secret.

| Situation | Question de l’assistant | Effet |
|---|---|---|
| Mandat peu documenté | « Qu’est-ce qui fonctionne déjà pour cette tâche et que souhaitez-vous conserver ? » | Établir la référence de comparaison. |
| Solution citée | « Est-ce une obligation, un choix du projet, une préférence ou simplement ce qui existe aujourd’hui ? » | Distinguer contrainte et option. |
| Portée ambiguë | « Cela concerne-t-il ce pilote, une équipe ou toute l’organisation ? Quelle décision ou quelle personne peut le confirmer ? » | Limiter l’usage de la réponse au dossier et demander la référence si nécessaire. |
| Besoin non couvert | « Y a-t-il une autre décision qui limite la conception, comme une région, une passerelle ou un produit à retirer ? » | Ajouter la capacité manquante au mandat et qualifier sa portée. |
| Désaccord | « La référence indique X et votre équipe utilise Y. Quelle exception ou évolution faut-il instruire ? » | Suspendre le choix concerné et poursuivre le reste. |

## Exemple de conversation

**Architecte** — Nous utilisons Kafka, mais uniquement pour les événements interapplications. Le moteur de recherche actuel doit rester en place pour le pilote.

**Assistant** — Je conserve le moteur actuel pour le pilote et je vérifierai ses performances. Je réserve Kafka aux événements entre applications. Le référentiel publie-t-il déjà les retraits de procédures, ou faut-il prévoir une autre synchronisation ?

**Architecte** — Les retraits sont disponibles par API uniquement.

**Assistant** — Je propose de vérifier les retraits via l’API. Kafka reste candidat pour les événements déjà publiés. Je demanderai un test de révocation pendant une interruption du flux avant de conclure.

Cette interprétation des phrases libres relève de l’assistant. Dans le terminal, saisir les réponses structurées. Si deux décisions sont indépendantes, créer deux besoins, par exemple événements de publication et retraits. Une limite rédigée dans une note doit être reprise manuellement dans la conception.

## Effets attendus

- PB-01 reprend la solution actuelle et ses limites comme référence.
- PB-02 réutilise les composants retenus et documente ce qui reste à adapter.
- PB-03 compare les options existantes et proposées à critères identiques. Un choix fixé limite les options, sans assouplir les seuils. Un candidat manquant doit être ajouté avec ses propres mesures.
- PB-04 et PB-05 reprennent les contraintes documentaires, d’identité et de délégation dans leurs contrats. Consigner les preuves à produire dans PB-06.
- Ne jamais publier une déclaration locale dans le catalogue commun sans validation distincte.

## Utilisation depuis l’archive extraite

Pour essayer l’entretien, lancer depuis le répertoire du kit avec Python 3.9 ou ultérieur.

    python3 atelier.py --entretien entreprise/consultation.json entreprise/profil.json D01.json entreprise/comparatif.json

Le premier écran permet de corriger une capacité déjà documentée. Appuyer sur Entrée pour les lacunes. Le programme pose jusqu’à trois questions de capacité par passage, puis propose de sauvegarder. Rejouer la même commande pour poursuivre. Le comparatif est facultatif. Pour un démarrage sans référentiel, remplacer le profil par entreprise/sans_profil.json et choisir un nouveau nom de session.

Pour consulter sans modifier les réponses fictives et voir le filtrage effectif de PB-03, lancer la commande suivante.

    python3 atelier.py --avis entreprise/consultation.json entreprise/profil.json entreprise/exemple_reponses.json entreprise/comparatif.json

Le rapport attendu figure dans entreprise/avis_entretien.md. La commande --avis fonctionne également avant toute réponse avec un chemin de session inexistant.

**Statuts de l’entretien** — existant indique la solution en usage, prefere la première option à examiner, retenu un choix fixé pour le mandat, exclu une option écartée du mandat, aucun l’absence de solution connue, inconnu un point à vérifier. Une déclaration ne modifie pas le statut officiel. Pour corriger un inconnu, choisir explicitement la capacité au prochain passage. La dernière réponse d’une capacité s’applique et les précédentes restent consultables dans historique.

**Limites** — Le terminal travaille sur les besoins énumérés dans le mandat et un choix courant par capacité. Ajouter les capacités propres au projet dans besoins. Les noms sont appariés sans distinction de casse avec espaces normalisés, sans résolution d’alias. Le comparatif porte sur une capacité et un dossier. Utiliser des identifiants cohérents et examiner les dépendances avant décision. Les droits, sources et limites en texte libre ne sont pas vérifiés automatiquement. Les sessions sont des fichiers JSON locaux en clair, à protéger comme le dossier. Les commandes historiques restent indépendantes du mode entretien.
