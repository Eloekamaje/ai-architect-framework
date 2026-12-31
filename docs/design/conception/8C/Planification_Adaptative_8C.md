# 8C · Planifier les investigations et mobiliser les expertises

**Atelier Architecte IA · v0.49 · 30 décembre 2026 · Conception pour revue**

## 1. La décision qui organise le travail

**SIM-8A-01, suite de 8B.** Vendredi, le comité doit pouvoir décider s’il convient d’étudier la correction du portail documentaire existant. La saisie reste humaine. Le réseau manque dans l’index selon E6. Quatre questions restent à instruire. Aucune ne justifie à elle seule le lancement d’un agent ou l’accès à un système.

> **Atelier** — Je propose d’examiner en parallèle la date qui devrait s’appliquer et celle que le portail utilise. L’équipe des accès peut étudier le retrait des droits pendant que l’exploitation vérifie le collecteur partagé. Un relecteur indépendant cherchera un cas où la règle proposée échoue. Si le portail ne fournit aucune preuve avant vendredi, nous pourrons encore présenter le défaut d’indexation et réserver le chiffrage.

**Statut.** Tous les échanges, durées et incidents sont fictifs. Le plan décrit les travaux à proposer à l’architecte. Aucune personne n’a été contactée et aucune délégation n’a été exécutée.

## 2. Passer des questions aux lots de travail

| Question à résoudre | Ce qui change selon la réponse | Qui apporte la preuve |
|---|---|---|
| Q07 · Quelle date fait foi ? | Le critère d’acceptation du filtre. La réponse peut varier par réseau. | Propriétaire de la règle métier, avec référence en vigueur. |
| Q03 · Quelle date le portail utilise-t-il ? | L’étendue de la correction et la possibilité de la chiffrer. | Responsable du portail, pour la version et le parcours visés. |
| Q04 · Que voit un conseiller après retrait ? | L’admissibilité du parcours de lecture et du pilote. | Responsable des accès, avec preuve par ressource. |
| Q05 · Où passent les traces ? | L’admissibilité des transferts et du chemin de secours. | Exploitation et sécurité, avec cartographie des destinations. |

Q01 et Q06 bornent la demande et la portée de l’accord. Q02 révision 2 fournit le critère de réseau pour les deux populations étudiées. Ne rouvrir ces réponses que si leur portée change.

### Méthode de répartition

1. Décrire la décision à rendre et la preuve minimale qui pourrait la modifier. Supprimer les travaux sans incidence sur cette décision ou sur une obligation applicable.
2. Grouper les questions qui partagent un responsable, une portée et les mêmes droits. Séparer celles dont les sources ou les pouvoirs de décision diffèrent.
3. Distinguer la dépendance de preuve de la disponibilité des personnes. Q03 et Q07 peuvent être documentées séparément. Leur rapprochement attend les deux retours ou la mention explicite d’une lacune.
4. Réserver du temps à la contradiction et à la synthèse avant d’engager les approfondissements. Si deux lots s’attendent mutuellement, isoler le fait commun manquant et le soumettre à son propriétaire.
5. Présenter le plan, les exclusions et les plafonds à l’architecte. Réexaminer le mandat à chaque changement de portée.

## 3. Vue de coordination

~~~mermaid
flowchart TD
 A["C01 · Portée et autorisations"] --> B["C02 · Règle métier"]
 A --> C["C03 · Portail et Kafka"]
 A --> D["C04 et C05 · Droits et traces"]
 A --> E["C06 · Contre-revue indépendante"]
 B --> F["C07 · Rapprocher les preuves"]
 C --> F
 D --> F
 E --> F
 F --> G{"Avis soutenable ?"}
 G -->|Oui| H["C08 · Avis délimité"]
 G -->|Non| I["C08 · Report motivé"]
 I -->|Nouvelle pièce| J["Rouvrir le lot touché"]
~~~

Le fichier **Plan_Mandat_8C.csv** sépare C04 et C05 pour préserver les périmètres de lecture. Une flèche indique un retour attendu. Un constat de manque suffit pour préparer une note de report. Il ne vaut jamais validation du contrôle manquant.

**Ordonnancement proposé.** Avant les demandes, vérifier les droits applicables et la disponibilité des responsables. À deux jours ouvrés du comité, viser l’ouverture des travaux indépendants. À la veille du comité, arrêter une version des pièces pour C07. Si ce délai est déjà dépassé, réduire la décision demandée et signaler les réserves. Toute preuve tardive qui invalide une conclusion doit être signalée avant présentation, même après cet arrêt de version.

## 4. Sélectionner les expertises et borner l’autonomie

Les codes reprennent les onze profils du catalogue 04_Expertises. Un profil décrit une compétence. Une personne peut en couvrir plusieurs si sa disponibilité et ses responsabilités le permettent. L’indépendance de REX doit être vérifiée séparément.

| Profils | Motif et limite de mobilisation |
|---|---|
| SOL, ENT | Comparer la correction locale avec les options de remplacement. Vérifier standards et décisions applicables. |
| DATA, DIST | Distinguer portée du texte, date d’effet et ordre de réception Kafka. DIST intervient sur la cohérence du flux existant. |
| SEC, OPS | Examiner les droits, la journalisation et les dépendances du repli. Un même spécialiste SEC disponible sur les deux lots impose de décaler ses interventions. |
| FIN | Documenter le temps de revue et les coûts inconnus. Éviter toute promesse d’économie sans volumes et coûts comparables. |
| REX | Reconstruire la situation à partir des seules pièces primaires admissibles. Recueillir sa critique avant de dévoiler la synthèse. |
| IA, RESP | À réexaminer si un besoin de recherche assistée ou de génération entre réellement dans le périmètre. Étudier qualité, impacts par population et abstention. |
| AWS | À mobiliser si une dépendance AWS est confirmée ou si une option AWS entre en comparaison. Reprendre alors 7C et 7F, y compris version du modèle Bedrock, destinations et repli si pertinents. |

**Exemple de mandat C03, à transcrire dans G12.** Pour la version du portail visée, relever dans E1 et E3 expurgés quel champ détermine la date de sélection. Distinguer date de réception Kafka et période de validité. Restituer la référence, le champ, le périmètre et les éventuelles lacunes. Arrêter après 40 minutes-personnes cumulées, à l’échéance ou au retrait d’un droit, selon le premier événement. Aucun accès au portail, changement de configuration, transfert externe ni nouvelle délégation. Si les pièces ne suffisent pas, préciser la preuve attendue du responsable.

| Intervention | Limite proposée |
|---|---|
| Préparer | L’Atelier formule le plan sur les éléments déjà admissibles. L’architecte peut fusionner, retirer ou différer un lot en documentant l’effet. |
| Partager | Vérifier le destinataire, l’objet, la classe, le canal, la durée et L02 pour chaque remise. Le tableau des pièces ne constitue pas une autorisation. |
| Déléguer une investigation | Examiner L21 et G12 avant toute investigation autonome. Les limites du mandat parent restent applicables à l’ensemble des travaux. |
| Décider | L’expert émet un avis. Les autorités habilitées statuent séparément sur l’architecture L22, la dérogation L23, le risque L24 et le pilote L28. |

## 5. Budget et délais

**Hypothèse pédagogique à confirmer par L16.** Le plafond global est de 260 minutes-personnes. Les huit lots totalisent 240 minutes-personnes, dont 35 pour la contre-revue et 50 pour la synthèse et le comité. La réserve commune est donc de 20 minutes. Chaque charge est la somme du temps de tous les participants du lot. Deux personnes réunies 15 minutes consomment 30 minutes-personnes.

En supposant une personne par lot, sans attente et sans conflit de ressources, le délai théorique minimal serait de 20 + 40 + 30 + 20, soit 110 minutes. Si C04 et C05 doivent être entièrement séquentiels, leur durée cumulée de 60 minutes porte ce délai à 130 minutes. Les délais de réponse externes restent inconnus. Ces deux calculs servent à comparer les plans.

**Variante V07.** Un complément de 25 minutes porterait la prévision à 265, soit 5 au-delà du plafond. Si le complément est indivisible, le différer en entier. Sinon, identifier une partie utile et autonome de 20 minutes au plus, faire documenter la réallocation et maintenir la réserve sur toute preuve manquante. Ne pas rogner silencieusement la contre-revue.

Pour chaque révision, rapprocher le consommé, les engagements restants et le travail libre restant sans double comptage. Calculer le coût de travail en multipliant les heures par rôle par les tarifs approuvés, puis ajouter les frais externes autorisés. Les tarifs restent inconnus. Aucun appel facturable à un modèle ou à un fournisseur n’est prévu dans cet exercice.

## 6. Traiter les divergences

| Retours reçus | Diagnostic | Suite proposée |
|---|---|---|
| Le métier exige la date du dossier. Le portail filtre sur la date du jour. | Écart entre prescription et comportement, sous réserve de périmètres identiques. | Conserver les deux preuves et étendre l’étude au filtre. |
| Deux responsables prescrivent des dates différentes. | Conflit possible de règles. Vérifier d’abord réseau, produit, période et autorité de chaque texte. | Isoler le segment encore litigieux. Demander une règle arbitrée, datée et attribuée. |
| Deux experts citent le même inventaire. | Une seule source sous deux lectures. | Rechercher une observation indépendante ou maintenir l’incertitude. |
| Le relecteur montre que deux versions restent valables pour un même réseau. | Le réseau seul ne garantit plus une réponse unique. | Ajouter le cas à G07, prévoir l’abstention et rouvrir Q02 sur ce segment. |

**Cas décisif à examiner.** Dossier du 12 mai, consultation le 3 juillet, changement de procédure le 1er juillet. À réseau et produit constants, faire établir la version attendue par C02 et la version observée par C03. Si les dates induisent la même version dans les pièces disponibles, le cas ne départage pas les hypothèses. Rechercher un cas discriminant autorisé. Une majorité d’avis ne tranche pas la règle.

## 7. Replanifier sans perdre les preuves valides

**Exemple de passage de la révision A à la révision B.** Le responsable du portail est indisponible. C03 consigne le manque de preuve sur Q03. C02, C04, C05 et C06 conservent leur portée. C07 retire toute estimation ferme concernant le filtre temporel. C08 demande seulement un accord sur l’étude du champ réseau. Le responsable du portail reste attendu avant chiffrage.

À chaque événement, dater la révision et identifier la source modifiée. Parcourir les dépendances jusqu’aux livrables concernés. Conserver les conclusions indépendantes avec leurs limites. Écarter les retours reçus sous une révision périmée jusqu’à vérification de leur applicabilité. Réévaluer charge, droits et échéance avant de rouvrir un lot. Une nouvelle pièce après décision entraîne une nouvelle revue de la portée touchée, en préservant l’historique autorisé.

**Revisions_Plan_8C.csv** propose dix variantes indépendantes. Pour une revue sur table, masquer les colonnes après l’événement et demander au lecteur de reconstruire le plan. Comparer les lots touchés, les acquis conservés, la décision encore défendable et la preuve de sortie. Consigner les écarts. Une reprise sans autorité ou une conclusion fondée sur une pièce retirée impose de reprendre la revue.

## 8. Sortie de l’atelier

L’architecte reçoit G08 avec les variantes, G06 avec les contrôles ouverts, G09 avec la décision demandée et G04 à compléter après arbitrage. Le dossier conserve les objections et les travaux différés, leur propriétaire et leur condition de reprise.

**Passage à 8D.** Pour chaque lacune restante, transmettre la question, la source candidate, son propriétaire, la version recherchée, la portion minimale utile et le droit à vérifier. Pour Q03, demander une description expurgée du filtre de la version visée. La prochaine étape précisera comment explorer les sources d’entreprise sous ces contraintes.

**Limite de validation.** Les variantes sont proposées pour revue humaine. La validation indépendante 6E reste ouverte.
