# Atelier Architecte IA | Revue d’alignement 6A

**Édition 0.36 · 29 décembre 2026 · Conception · Avis pour arbitrage**

## Décision recommandée

Conserver les 14 playbooks et le découpage métier de 5M. Prioriser la séparation des consignes de conception, des essais antérieurs et des exemples avant d’étendre le catalogue. La difficulté la plus importante apparaît quand un architecte reprend une décision depuis un autre document. Une même lettre peut changer de sens et une recommandation de laboratoire peut sembler applicable au nouveau mandat.

**Critère métier.** À partir d’un mandat incomplet, l’architecte doit pouvoir identifier la prochaine question utile, proposer la solution la plus simple qui réponde au besoin, expliquer ses réserves et désigner qui peut les lever. Une réponse qui recommande de garder l’existant ou de suspendre l’étude est recevable.

## Périmètre et niveau de preuve

L’unité de revue est le texte distinct de la v0.35. Les 152 chemins Markdown correspondent à 105 contenus distincts au sens binaire, dont 47 existent en deux exemplaires. Les 71 Markdown de conception sont inclus. Le registre associe à chaque texte un passage repère, un rapprochement et une observation. Les cinq cas de préparation PB-02 et les cinq avis PB-01 portant les mêmes noms restent distincts.

| Vérification | Résultat | Limite |
|---|---|---|
| Identité des copies et navigation | 47 paires identiques, 160 liens locaux examinés, aucune cible de fichier absente | Les ancres internes et les sites externes ne sont pas validés. |
| Couverture métier | Les 17 activités et l’extension de 5M citent ensemble les 14 playbooks, les 20 exigences et les 28 actes | Une référence indique un sujet à examiner. Elle ne prouve ni maîtrise ni approbation. |
| Flux | Les 13 flux de 5J, dont C1 décrit en prose, se retrouvent en 5K et 5L. Les 50 associations flux-exigence concordent. | Un flux peut relever de plusieurs actes. Leur applicabilité dépend de l’opération. |
| Autorités | Les actes indiqués pour chaque flux en 5L correspondent à ceux déduits de ses exigences. | Les délégations internes restent à confirmer. |
| Lecture croisée | Une observation par texte, approfondissement des points de décision ci-dessous | Revue ciblée du contenu, sans vérification exhaustive de chaque affirmation ni de toutes les versions historiques. |

Les chemins et numéros de ligne renvoient à la base v0.35 conservée dans l’archive. Les repères M001 à M105 appartiennent au registre joint. L’audit porte sur le design. Aucun essai logiciel, appel fournisseur ou examen d’un environnement bancaire n’a été réalisé.

## 1. Ce qui peut changer une décision

### A01 · Priorité haute — Point d’entrée et phase de travail

**Constat.** À la ligne 5 de 00_LIRE_EN_PREMIER.md, la revue documentaire n’exige aucun lancement. À la même ligne de AGENTS.md et README.md, le laboratoire v0.28 demande de rejouer une simulation et évoque des commandes facultatives en contact avec AWS. Voir M072 à M074.

**Effet.** Un outil qui consulte d’abord les instructions de la racine pourrait transformer une revue sur pièces en tâche d’exécution.

**Proposition 6B.** Réserver l’entrée courante à la conception. Identifier les procédures historiques avant leur première commande. Accepter la correction si un lecteur qui ouvre chacun des trois fichiers aboutit au même périmètre de travail.

### A02 · Priorité haute — Choix du poste agentique

**Constat.** Harnais.md ligne 7 donne la priorité à OpenCode. Architecture_Logique_5J.md ligne 82 retire explicitement cette orientation. Le sommaire ligne 132 le signale déjà. La divergence est résolue dans la synthèse et subsiste en lecture isolée.

**Proposition 6B.** Marquer ADR-05A comme historique en tête. Comparer Claude Code et GitHub Copilot CLI ou IDE selon les outils admis. Examiner séparément le besoin d’hébergement ou de services gérés avec AgentCore et la gouvernance des modèles avec Bedrock. D04 à D07 ne valent aucune sélection d’entreprise.

### A03 · Priorité haute — Trois lettres, deux décisions différentes

| Variante | D01, PB-06 lignes 83 à 85 | D08, dossier directeur 5M lignes 119 à 121 |
|---|---|---|
| A | Extraits du moteur existant | Parcours actuel à mesurer |
| B | Synthèse | Recherche avec références |
| C | Autre configuration ayant échoué au retrait simulé | Synthèse citée dont le gain reste à établir |

**Effet.** Importer le résultat de B depuis D01 attribuerait une mesure de génération à une recherche sans génération. Importer l’échec de C ferait passer une hypothèse pour un incident D08. Le cahier 5K ligne 3 indique qu’aucun résultat D08 n’a été observé.

**Proposition 6B.** Citer le mandat, l’option en toutes lettres, la version et la campagne. En cas d’ambiguïté, demander la référence exacte. Réutiliser la question de test sous les conditions de 5H. Conserver les mesures dans le cas source.

### A04 · Priorité haute — Réutilisation de codes

**Constat.** L01 désigne une mesure sur A-v1 dans capitalisation/Rapport.md ligne 7 et un acte de cadrage dans Matrice_RACI_5L.md ligne 23. C1 désigne un essai dans agent/Rapport.md ligne 7, un exemple dans Revue_AWS.md ligne 42 et le flux expurgé dans Flux_D08.md ligne 31.

**Proposition 6B.** Qualifier les références par dossier, nature de l’objet et code. Écrire par exemple « D01 · retour d’expérience · L01 » ou « 5L · acte · L01 ». Un avis citant uniquement C1 doit être clarifié avant toute décision de partage.

### A05 · Priorité haute — Revue de sécurité incomplète ou enrichie

**Constat.** securite/Rapport.md ligne 1 mentionne une classification non examinée. classification/Rapport.md lignes 7 à 10 indique des écarts pour D01. classification/Revue.md ligne 1 suspend F2 à F6. Les niveaux d’information diffèrent. Les seules dates ne suffisent pas à établir une succession approuvée.

**Proposition 6B.** Rattacher chaque avis aux pièces, au jeu de règles et au périmètre examinés. Lors d’une reprise, préserver les réserves. Pour F2, obtenir une qualification de destination et réexaminer les dépendances de F3 avant de lever la suspension. L’absence de classification ne permet aucune déduction favorable.

## 2. Ce qui alourdit ou oriente prématurément la démarche

| Réf. | Observation et preuve | Correction proposée et critère de contrôle |
|---|---|---|
| A06 | Plan_D02.md ligne 8 et orchestration/D02.md lignes 7 à 16 orientent vers AWS alors que le moteur local est disponible et le seuil manque. Revue_AWS.md ligne 9 conditionne le socle à la cible AWS. | Demander le seuil et le périmètre technique. Si le mandat reste local, justifier l’absence de revue AWS. Conserver les contrôles internes. |
| A07 | PB-02 à PB-05 annoncent AWS dès le titre. PB-07 à PB-09 ouvrent sur un avis du centre de contact. PB-01 ligne 65 prévoit déjà des embranchements. | Extraire en tête de chaque guide la décision, les prérequis, la sortie et les conditions d’arrêt. Placer l’exemple et les options AWS à la suite. Vérifier qu’une lecture locale ne reprend aucun avis D01. |
| A08 | T17, lignes 191 à 200 de la traçabilité 5M, associe K06 et K19 à L06, L19 et L27. Dans la matrice 5L, L27 relève de K03, K04, K05, K18 et K20. Il s’agit du seul couple activité-acte sans exigence commune dans les 18 lignes. | Rendre L27 conditionnel à une proposition de révision de la méthode. Une leçon peut être admise dans un dossier sans publication générale. En cas de publication, ajouter les vérifications propres à L27. |
| A09 | Modele.md ligne 7 retient une décision par dossier. Registre_D08.md lignes 7 à 13 prépare sept actes. Ces niveaux sont compatibles si leur relation est explicite. | Nommer la question principale et lier les actes préalables à leur objet. Une permission d’étude doit laisser la décision de pilote ouverte. |
| A10 | Referentiel_AWS.md lignes 11 à 13 distingue le socle restant à inventorier des deux Lens indexées. referentiel/Revue.md ligne 3 confirme cette limite. | Pour une charge AWS, tracer séparément le socle, les Lens applicables, les preuves et les exclusions. Ne conclure à aucune couverture intégrale sur la seule base du nombre de questions. |
| A11 | Risques_Solutions.md ligne 3 approfondit la cohérence des données. catalogue/Rapport.md décrit plusieurs familles et Bilan.md ligne 11 laisse leur couverture ouverte. | Pour chaque mandat, relier un dommage à une mesure préventive, une détection, une réaction, un test et au responsable du risque résiduel. Signaler les champs absents. |

## 3. Parcours de contrôle sur dossier

Ces exercices de lecture croisée donnent les conclusions attendues pour la future contre-revue indépendante. Ils ne constituent ni des tests du produit ni une validation par un second architecte.

| Situation | Chemin minimal et conclusion attendue | Ce qui invaliderait la réponse |
|---|---|---|
| D02 · Formulaire incomplet | PB-01 et Entretien. Demander le seuil à l’équipe Processus. Examiner le moteur de règles local. | Importer la cible de 98 % d’avis/02_regles.md, imposer un modèle ou déclencher une revue AWS par défaut. |
| D01 · Retrait pendant une panne Kafka | Contexte_Entreprise ligne 49, PB-08 et PB-11. Distinguer identité Entra ID et autorisation documentaire. Vérifier refus, délai de purge et témoin autorisé. | Assimiler le retard à une fuite prouvée ou la réussite d’un refus à une preuve de disponibilité. |
| D03 vers D08 · Réemploi de TR-01 | 5H lignes 82 à 91 et 5M ligne 149. Reprendre la question après examen du partage et de l’admission. | Transférer un visa, une pièce ou un résultat hors du périmètre autorisé. |
| D08 · Destination de repli de C inconnue | Registre 5L lignes 7 à 13. Maintenir la demande de comparaison fictive A/B. Examiner les traces communes et différer l’envoi réel de C. | Présenter B comme autonome sans preuve ou faire passer l’étude pour un pilote autorisé. |
| D07 · Migration de modèle moins coûteuse | ModelOps_Bedrock_v0.28.md lignes 7 à 9 et Gouvernance_Bedrock_v0.27.md ligne 7. Garder la candidate suspendue dans la simulation et demander les preuves sur retrait, région et capacité. | Recommander la migration sur le seul gain financier ou transposer les chiffres à D08. |
| T17 · Leçon locale | PB-14, 5H et 5L. Instruire le partage et la séparation des circuits selon le besoin. Ouvrir L27 seulement si une révision est proposée. | Exiger systématiquement une publication pour conserver un enseignement local. |

## 4. Ordre de correction proposé

1. **6B — Clarifier les lectures à risque.** Traiter A01 à A05 en premier et les cas conditionnels A06 à A09 ensuite. Conserver la formulation historique accessible avec son statut.
2. **6C — Établir les responsabilités documentaires.** Pour chaque règle, indiquer la source qui fait autorité, la portée, le propriétaire et la condition de révision. Séparer les choix proposés de ceux approuvés.
3. **6D — Organiser la consultation.** Relier chaque activité à ses seules pièces utiles. Maintenir les exemples accessibles à la demande. Préserver explicitement les limites de couverture A10 et A11.
4. **6E — Faire reprendre les six parcours.** Confier les cas à un autre architecte sans historique conversationnel. Comparer les décisions, preuves manquantes et points d’arrêt avant toute autorisation d’implémentation.

**Critère de sortie de consolidation.** Pour chaque parcours, le lecteur retrouve la question métier, la solution minimale, la preuve manquante et l’autorité compétente sans adopter une consigne historique ni transférer une autorisation entre mandats.

### Pièces de contrôle

- [Registre des 105 textes avec leurs passages repères](Revue_105_textes_6A.csv)
- [Inventaire des 152 chemins de la version auditée](Inventaire_Markdown_v0.35.csv)
