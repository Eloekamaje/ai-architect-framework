# 19 · Revue de conception pour le mandat d’architecte senior IA

Édition 0.64 · 30 décembre 2026 · Complément au guide 18 et à la revue 17

**Conclusion.** Le dossier permet d’instruire les six missions reformulées en 5M. La preuve qu’une équipe peut reprendre une recommandation et l’appliquer dans son domaine reste à recueillir. Les scénarios ci-dessous sont fictifs. Aucun contrôle bancaire interne, résultat de test ou accès à un modèle n’est présumé.

Pour une revue, choisir une ligne en 19J, ouvrir son playbook dans 03_Playbooks et son gabarit dans 7E. Sélectionner ensuite un cas 19EF. Consigner la décision, la pièce consultée et sa version, le responsable et la condition de réouverture. Si une pièce indispensable manque, inscrire « à instruire » et limiter la recommandation au périmètre démontré.

## 19A · Revoir l’ingénierie logicielle

L’[annonce publique](https://www.emplois.ca/national-bank-of-canada/jobs/architecte-ai-montreal-qc-958543eb4235) mentionne Python dans les prérequis d’ingénierie logicielle. Le numéro 36706 provient du mandat communiqué. La copie publique ne permet pas à elle seule de confirmer ce numéro. Le langage du framework reste ouvert. Aucune ligne de code n’est attendue dans cette revue.

**Exemple de revue T10.** Un service reçoit un événement Kafka et demande une synthèse à un modèle. Le délai expire après l’enregistrement du brouillon. Le même événement revient. Où vérifie-t-on que l’opération a déjà eu lieu ? Demander le diagramme de séquence et les contrats de l’événement, du service et de l’outil. Identifier le propriétaire de l’état métier.

| Point à examiner | Preuve attendue | Motif de réserve |
|---|---|---|
| Identité | Correspondance entre identité Entra ID, portée OIDC, utilisateur et dossier demandé | Le service accepte un identifiant fourni par le modèle comme preuve de droit |
| Message | Version du schéma, clé métier et traitement des doublons | Une reprise peut créer deux effets |
| Outil | Validation des arguments par le service, limites, erreur explicite | La seule protection est la description de l’outil |
| Java / Spring Boot si présent | Frontière transactionnelle, acquittement Kafka et politique de reprise du client | Deux mécanismes relancent indépendamment la même demande |
| Python si présent | Contrat de validation à l’exécution, délais des appels asynchrones et versions des dépendances | Une annotation est considérée comme contrôle suffisant |
| Inspection impossible | Liste des contrats ou extraits autorisés manquants | Un schéma seul ne justifie pas une conclusion sur le code réel |

**Avis proposé.** Conserver le traitement manuel si l’effet reste indéterminé. Condition de levée à documenter par l’équipe applicative avec deux traces simulées de la même demande et un seul effet métier. L’architecte examine les pièces, le propriétaire du service tranche selon les délégations 5L.

## 19B · Industrialisation et gestion des changements

| Étape | Pièce et responsable proposé | Décision attendue |
|---|---|---|
| Définir la version | Plateforme et équipe IA associent application, infrastructure déclarative, modèle Bedrock ou autre, région, règles de routage, prompt, corpus, index, outils et jeux d’évaluation | Refuser une comparaison si la version d’origine est inconnue |
| Examiner le changement | Plateforme produit le différentiel IaC, les droits modifiés, les dépendances et les écarts avec l’environnement cible | Faire examiner tout élargissement de droit ou de destination par la sécurité |
| Évaluer | Métier et validation comparent le candidat et la référence sur les mêmes cas, par population | Un cas d’accès indu bloque l’avis favorable même si la qualité moyenne augmente |
| Préparer l’ouverture | Exploitation indique périmètre pilote, limites de coût et délai, alertes, responsable d’arrêt et procédure manuelle | Maintenir le pilote fermé si personne ne peut interrompre l’usage |
| Revenir en arrière | Exploitation démontre sur dossier la compatibilité modèle, prompt, index et outils antérieurs | Si l’ancien modèle est indisponible, suspendre la génération et revenir au parcours validé |

Pour un retrait de modèle Bedrock, identifier tous les usages du modèle et ses remplaçants admissibles. Vérifier disponibilité, territoire, coût et autorisation avec les pièces datées du fournisseur. Rejouer dans le plan d’essai les cas critiques par usage, y compris l’abstention. Aucun changement implicite de fournisseur ou de région. PB-09 prépare la remise, PB-11 organise la reprise. Cette édition définit les vérifications à prévoir.

## 19C · Diagnostiquer une réponse incorrecte

Exemple fictif. Une note cite un tarif périmé. Reconstituer la date de référence, la source qui faisait autorité, les passages accessibles et récupérés, puis la sortie. Examiner les causes dans cet ordre.

1. Si la nouvelle version est absente du corpus, vérifier publication, synchronisation et retrait de l’ancienne version. Changer le modèle ne corrige pas ce défaut.
2. Si elle existe mais manque dans les premiers résultats, comparer découpage, filtres de validité, recherche hybride et reclassement à droits constants. Mesurer la proportion de questions dont une source attendue figure dans les k premiers passages.
3. Si le bon passage est présent, compter les affirmations vérifiables effectivement étayées sur toutes les affirmations vérifiables. Faire arbitrer les désaccords du juge automatique par un expert métier.
4. Si deux sources d’autorité égale divergent, montrer le conflit à la personne habilitée et suspendre la conclusion. Mesurer séparément les abstentions correctes sur cas ambigus et les refus inutiles sur cas répondables.

Comparer d’abord le parcours actuel, puis règles, recherche seule, RAG et agent si plusieurs actions conditionnelles sont nécessaires. Un ajustement du modèle exige un besoin stable, des exemples autorisés et un bénéfice mesuré face à une consigne simple. Comparer Claude via Bedrock, une offre OpenAI approuvée ou une solution locale sur un même périmètre autorisé. Séparer modèle, canal d’accès et hébergement. Rapporter le coût par dossier accepté, la latence au 95e percentile et les échecs par segment. Si aucun dossier n’est accepté, le coût unitaire est indéfini.

## 19D · Deux références candidates pour le catalogue 7A

| Référence | Parcours et invariant | Paramètres à recueillir | Quand l’écarter |
|---|---|---|---|
| R1 · Consultation sourcée | Identité → contrôle des droits → recherche datée → vérification des citations → brouillon révisable | Annuaire, sources d’autorité, index existant, fraîcheur et modèle éventuel | Une règle exacte suffit ou les droits ne peuvent être reproduits sur l’index |
| R2 · Instruction d’une exception | Événement → vérification de l’état → outils en lecture → proposition → décision humaine → service métier autorisé | Kafka ou file existante, identité déléguée, outil, durée de validité et clé de reprise | Aucun responsable de l’effet ou aucun moyen de lever une incertitude sur l’état |

Demander à l’entreprise quels composants sont obligatoires, approuvés, en retrait ou interdits. Inscrire pour chacun propriétaire, portée, version, justification et date de vérification. Étudier la conservation de Kafka local et d’Entra ID avant une substitution. Examiner AgentCore uniquement si une fonction d’exécution ou de supervision est requise. Claude Code et Copilot CLI sont des interfaces possibles pour l’architecte. Leur disponibilité ne confère aucun accès aux dossiers clients.

Avant de proposer une norme, comparer deux contextes, consigner une exception et soumettre la règle à l’autorité d’architecture. Une référence candidate conserve ce statut tant que la réutilisation n’est pas démontrée.

## 19E · Marchés des capitaux

**Mandat fictif.** Préparer pour un analyste une note interne sur les écarts entre deux publications d’un émetteur à une heure donnée. Écarter toute transmission d’ordre. La recherche chronologique constitue la référence sans génération. R1 devient pertinente si la synthèse réduit le temps de vérification sans perte de précision.

Le responsable des données précise les droits de diffusion, les fuseaux, la date de disponibilité et les corrections. Distinguer la date du fait de celle à laquelle l’information était disponible. Une correction ultérieure justifie deux vues datées. Interdire le mélange silencieux. Livrer une note avec sources et une liste des écarts non résolus. Mesurer le temps médian de validation et les erreurs de chronologie sur les cas MC.

## 19F · Gestion de patrimoine

**Mandat fictif.** Préparer une rencontre à partir de pièces du dossier autorisé. Le conseiller vérifie les faits. Exclure la recommandation de produit et l’envoi au client. Comparer une fiche structurée remplie par règles avec R1. Introduire R2 pour demander la résolution d’une pièce manquante seulement si le responsable le demande.

Une note récente contredit le profil validé. Présenter les deux dates et demander une clarification au conseiller. Ne déduire aucun changement de tolérance au risque. Mesurer les omissions importantes, les corrections par dossier et le temps de préparation. Le métier doit définir ce qui constitue une omission importante avant comparaison.

## 19G · IA responsable et risque de modèle

Tenir une fiche par usage et version. Décrire finalité, personnes touchées, exclusions, données autorisées, limites, responsable, validation indépendante selon le risque, contestation et date de revue. Inclure l’exposition des personnes qui se fient à la réponse.

Exemple pédagogique. Sur 40 dossiers francophones et 40 anglophones comparables, 8 et 2 omissions donneraient 20 % et 5 %, soit 15 points d’écart. Ces chiffres fictifs motivent une enquête sur la qualité des sources, la recherche et la génération. Ils ne permettent pas d’attribuer une cause. Faire revoir les cas par des spécialistes bilingues, documenter les limites de l’échantillon et définir les conditions de reprise. Toute évolution de finalité rouvre la classification, y compris celle des traces et retours humains.

## 19H · Questions à instruire dans une banque canadienne

Ces pistes de revue dépendent de l’entité juridique, de l’activité et de la date. Demander aux fonctions compétentes de confirmer l’applicabilité, la politique interne, les preuves requises et la prochaine revue. Aucun avis juridique ni constat de conformité.

| Référence | Question de conception | Pièce à demander |
|---|---|---|
| [BSIF B-10](https://www.osfi-bsif.gc.ca/fr/consignes/repertoire-consignes/ligne-directrice-sur-gestion-du-risque-lie-tiers) | Quelles dépendances envers les tiers et leurs sous-traitants subsistent en cas de retrait ? | Cartographie, analyse de criticité et plan de sortie |
| [BSIF B-13](https://www.osfi-bsif.gc.ca/fr/risques/gestion-du-risque-lie-technologies-du-cyberrisque) | Qui surveille les changements, les accès et les incidents ? | Responsabilités, alertes et scénario de reprise |
| [BSIF E-23, édition 2027](https://www.osfi-bsif.gc.ca/fr/consignes/repertoire-consignes/ligne-directrice-e-23-gestion-du-risque-modelisation-2027) | L’usage entre-t-il dans le périmètre de gestion du risque de modélisation ? | Avis de la fonction risque, inventaire et justification de la validation. [Prise d’effet annoncée au 1er mai 2027](https://www.osfi-bsif.gc.ca/fr/consignes/repertoire-consignes/ligne-directrice-e-23-gestion-du-risque-modelisation-2027-lettre). Vérifier séparément le cadre applicable avant cette date |
| Vie privée et règles sectorielles | Quelle finalité permet de traiter les notes, conserver les traces et réutiliser les sorties ? Quelles obligations de tenue de dossiers ou de supervision s’appliquent à l’entité ? | Avis daté des responsables vie privée, juridique et conformité, incluant les textes applicables et les limites de diffusion |

En cas d’incertitude sur les droits de réutilisation, poursuivre l’étude sur données fictives. Maintenir ouverte la décision relative aux données réelles.

## 19I · Accompagner une équipe

Préparer une séance de 45 minutes. Le métier expose une décision et le coût d’une erreur (10 min). L’équipe retrace un cas normal et un cas contradictoire (15 min). Architecture, données, cyber et risques confrontent deux options (10 min). Un membre de l’équipe reformule les limites, le repli et les pièces manquantes (10 min).

**Exemple de restitution au commanditaire.** « Nous pouvons préparer une fiche de rencontre sur les pièces autorisées. Le conseiller reste responsable de sa validation. Si le dossier comporte deux profils incompatibles, la fiche indique le point à éclaircir. Avant un pilote, le responsable des données doit confirmer quels documents peuvent être utilisés. »

Vérifier le transfert en demandant à une seconde équipe de traiter un cas inédit sans l’auteur. Conserver sa décision, les divergences et la correction proposée au playbook. Réexaminer après le premier incident ou changement de modèle.

## 19J · Lire la couverture

La matrice prolonge 5M et 7E. Les 17 activités sont une décomposition de travail des six missions. X01 est hors du décompte senior. Les cas sectoriels et le cadrage réglementaire sont des applications proposées. La couverture documentaire ne démontre ni l’expérience personnelle du candidat ni une validation en production.

- [Matrice des mandats](Matrice_Mandats_19J.csv) — retrouver l’activité, le gabarit, le chapitre de la vidéo et la preuve qui reste à obtenir.
- [Cas bancaires](Cas_Bancaires_19EF.csv) — préparer la contre-revue avec le métier. Tous les résultats sont attendus, aucun n’a été mesuré.

## Repères de la vidéo et de la transcription fournie

Le minutage suit la transcription fournie de la [vidéo de référence](https://www.youtube.com/watch?v=DCLIByl1H8I&t=29s). Les renvois servent à retrouver la méthode. Les décisions sectorielles, seuils et responsabilités restent à définir localement. La revue AWS 7C et la veille 7F conservent leur rôle pour vérifier les pratiques auprès des sources officielles. La transcription reste hors du dossier.

| Repère | Passage étudié | Application dans l’atelier |
|---|---|---|
| [Ch. 1 · 0:27](https://www.youtube.com/watch?v=DCLIByl1H8I&t=27s) | Mesurer avant de généraliser | 19E–F · définir le point de comparaison |
| [Ch. 3 · 13:27](https://www.youtube.com/watch?v=DCLIByl1H8I&t=807s) | Changement de modèle ou de fournisseur | 19B · conserver une solution de repli admissible |
| [Ch. 13 · 1:31:19](https://www.youtube.com/watch?v=DCLIByl1H8I&t=5479s) | Métadonnées et actualisation | 19E · dater les pièces et corrections |
| [Ch. 20 · 2:18:02](https://www.youtube.com/watch?v=DCLIByl1H8I&t=8282s) | Conditions d’arrêt | 19D · arrêter en cas d’état indéterminé |
| [Ch. 22 · 2:37:50](https://www.youtube.com/watch?v=DCLIByl1H8I&t=9470s) | Validation humaine | 19F · préciser qui arbitre une contradiction |
| [Ch. 23 · 2:48:23](https://www.youtube.com/watch?v=DCLIByl1H8I&t=10103s) | Validation effective des entrées d’outil | 19A · exiger une preuve côté service |
| [Ch. 30 · 3:41:53](https://www.youtube.com/watch?v=DCLIByl1H8I&t=13313s) | Régression sur un jeu stable | 19B · comparer deux versions à cas constants |
| [Ch. 36 · 4:18:11](https://www.youtube.com/watch?v=DCLIByl1H8I&t=15491s) | Traçabilité et fiches de modèle | 19G · retrouver la version impliquée |
| [Ch. 37 · 4:25:10](https://www.youtube.com/watch?v=DCLIByl1H8I&t=15910s) | Équité et suivi des usages | 19G · examiner les écarts entre populations |
| [Ch. 48 · 5:47:18](https://www.youtube.com/watch?v=DCLIByl1H8I&t=20838s) | Évaluation du RAG | 19C · dissocier recherche et fidélité |
| [Ch. 49 · 5:54:05](https://www.youtube.com/watch?v=DCLIByl1H8I&t=21245s) | Évaluation des agents | 19D · vérifier l’action et ses limites |
| [Ch. 50 · 6:00:34](https://www.youtube.com/watch?v=DCLIByl1H8I&t=21634s) | Régression et qualité continue | 19I · transformer une erreur en cas de référence |
