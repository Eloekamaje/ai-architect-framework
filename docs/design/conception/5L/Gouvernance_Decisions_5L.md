# Gouvernance et droits de décision
Atelier Architecte IA · Chantier 5L · Proposition de conception · 29 décembre 2026

## 01 · Qui peut engager l’entreprise ?

Dans D08, un comité apprécie le gain potentiel d’une synthèse de procédures. L’équipe ignore encore où aboutissent les traces et la route de secours du modèle. Le comité peut demander une étude sur des documents fictifs. Son avis favorable ne suffit pas pour transmettre de vrais documents.

**Principe proposé**

Chaque décision a un objet précis, une autorité identifiable et une durée de validité. Une même réunion peut traiter plusieurs décisions. Le compte rendu doit distinguer les pouvoirs exercés et les conditions restant à satisfaire.

| Décision | Autorité proposée | Limite du pouvoir |
|---|---|---|
| Choisir une architecture | Décideur d’architecture, sur avis de l’architecte et après contre-revue. | Le choix technique ne crée aucun droit de consultation ou de transfert. |
| Autoriser un flux | Propriétaire habilité des données pour une finalité et une destination vérifiées. | L’accord ne couvre pas automatiquement les traces, les replis ou un autre mandat. |
| Déroger à un standard | Autorité disposant d’une délégation pour la règle concernée. | Le périmètre reste limité à la règle, à la version et à la période indiquées. |
| Accepter l’exposition restante | Responsable du risque habilité dans la limite de sa délégation. | Un risque inconnu reste à instruire. Une interdiction reste applicable. |
| Ouvrir un pilote | Autorité d’ouverture après vérification des conditions applicables. | L’accord de pilote ne vaut pas autorisation de production. |

**Portée de ce document**

Les fonctions proposées doivent être rapprochées des délégations réelles de l’entreprise. Ce dossier ne confère aucun pouvoir. Le cas D08 reste fictif et la conception ne retient aucun outil d’exécution.

## 02 · Lire la matrice RACI

La matrice jointe décrit 28 décisions. Les lignes L01 à L20 reprennent les exigences K01 à K20. Les huit lignes suivantes traitent les décisions transversales, notamment la délégation, le traitement d’incident et la publication du framework.

| Lettre | Responsabilité humaine | Exemple pour L10, destination de traitement |
|---|---|---|
| R · Réalise | Prépare l’analyse, recueille les preuves et signale les limites. | L’équipe plateforme recense les régions, les voies de secours et les traces. |
| A · Autorité | Répond de la décision désignée et en signe la portée. Une seule fonction A figure par ligne. | Le propriétaire des données statue pour la classe et l’usage concernés, dans sa délégation. |
| C · Consulté | Fournit un avis avant la décision et indique les réserves de son domaine. | La sécurité et le détenteur de la politique examinent la portée territoriale. |
| I · Informé | Reçoit la conclusion utile dans les limites de ses accès. | L’architecte sait quelles options restent recevables sans recevoir les traces brutes. |

**Que faire lorsque deux signatures sont nécessaires ?**

Distinguer les actes successifs. En L19, le propriétaire confirme que le résultat expurgé peut quitter son circuit. En L06, l’autorité de partage valide le réemploi d’une leçon dérivée dans un autre mandat. Le second acte dépend du premier lorsque le résultat franchit ces deux frontières.

**Vérification avant attribution**

Associer chaque fonction à une personne ou une instance habilitée. Vérifier domaine, environnement, classe, opération, dates et éventuelle suppléance. Si un rôle est vacant ou si la séparation requise est impossible, transmettre le dossier à l’autorité de nomination et garder l’acte en attente.

**Agents et experts**

Les profils SEC, DATA, DIST ou REX désignent des expertises. Leur présence dans un atelier ne les investit d’aucun pouvoir de signature. La personne qui s’appuie sur un avis conserve sa responsabilité.

## 03 · Jusqu’où un agent peut-il aller ?

Les niveaux reprennent le playbook PB-05. L’autorité les attribue par opération. Un agent peut préparer un brouillon à partir de pièces fournies tout en restant privé d’accès aux dépôts qui les hébergent. Un numéro de niveau ne confère pas les droits des autres niveaux.

| Niveau | Travail envisageable | Frontière dans D08 |
|---|---|---|
| 0 · Conseiller | Expliquer un choix ou relever une incohérence sur les pièces déjà admises. | Expliquer pourquoi un retard Kafka ne suffit pas à établir une divulgation. |
| 1 · Investiguer | Choisir parmi les lectures autorisées du mandat dans un budget défini. | Rechercher une preuve de destination dans le périmètre admis. Tout accès réel reste exclu de l’exercice. |
| 2 · Préparer | Rédiger un brouillon privé, révisable et clairement identifié. | Préparer la note d’options A, B et C et les objections. L’architecte en vérifie les pièces. |
| 3 · Exécuter sous confirmation | Effectuer une action déjà admissible et précisément confirmée par une personne habilitée. | Réservé à une hypothèse de conception. Aucune soumission, publication ou écriture métier dans D08. |

**Délégation proposée pour l’atelier**

Pour un futur atelier, envisager les niveaux 1 et 2 sur des opérations circonscrites. Prévoir le niveau 0 si la lecture autonome n’apporte aucun avantage. Pour un niveau 3 éventuel, relier la confirmation à une personne, une version, un contenu, une action, une destination et une échéance.

**Quand interrompre la tâche**

Si l’une de ces conditions change, réexaminer la délégation. Si l’effet d’une action reste inconnu après une interruption, demander une preuve au destinataire avant toute répétition. Un expert ne peut élargir sa mission par sous-délégation.

**Droits réservés**

L’acceptation du risque, la levée d’une réserve, l’autorisation d’une nouvelle destination et la publication d’une règle restent humaines.

## 04 · Instruire une demande de dérogation

Le premier travail consiste à qualifier l’écart. Une route inconnue appelle une preuve. Une règle confirmée et applicable appelle son respect. Une demande de dérogation n’a de sens que si la règle prévoit une autorité capable de l’accorder.

**Chemin de décision proposé**

1. Vérifier la règle et sa portée. Si la preuve manque, isoler le flux et demander le complément.
2. Si l’écart est établi, vérifier qu’une dérogation est permise. Sinon, écarter l’option ou la corriger.
3. Examiner la compensation, l’exposition restante et les délégations. Consigner les actes distincts avant toute décision d’ouverture.

| Situation | Traitement proposé | Preuve exigée avant la suite |
|---|---|---|
| Information manquante | Qualifier le constat d’indéterminé. Préserver les travaux indépendants autorisés. | Pièce à jour et périmètre vérifié. |
| Interdiction confirmée sans voie d’exception | Écarter le flux. Revoir l’architecture ou réduire la portée. | Nouvelle option compatible avec la règle applicable. |
| Écart temporaire à une règle dérogeable | Nommer la compensation, son propriétaire, la durée et le plan de sortie. | Résultat de contrôle et décision L23 signée. |
| Risque résiduel après traitement | Décrire impact, population, incertitudes et mesures de suivi. | Décision L24 par l’autorité compétente, si elle est requise. |

**Échéance et retrait**

Conserver les statuts proposée, acceptée, refusée et retirée du PB-13. Une décision acceptée s’applique uniquement dans sa période de validité, début inclus et fin exclue. À l’échéance, vérifier le retour au standard ou obtenir un nouvel acte. Le silence du comité ne renouvelle rien.

## 05 · Arbitrer un désaccord et suspendre à temps

Un avis minoritaire peut révéler une dépendance commune. Avant de réunir un comité, l’architecte détermine si les avis concernent le même utilisateur, la même opération, la même période et la même version de la règle.

| Signal | Première responsabilité | Escalade ou condition de sortie |
|---|---|---|
| Deux avis diffèrent sur un fait | L’architecte isole la question vérifiable et demande une preuve discriminante. | Le propriétaire de la source confirme la version ou décrit ce qui reste inconnu. |
| Deux autorités revendiquent la même décision | Le responsable du mandat compare les actes de délégation. | L’autorité de nomination confirme la portée. Une majorité de voix ne crée pas de délégation. |
| Le risque dépasse la limite du signataire | Le porteur décrit les conséquences, les alternatives et le coût du report. | Une autorité disposant du mandat nécessaire statue. L’action reste suspendue entre-temps. |
| Une exposition est soupçonnée | L’intervenant interrompt sa tâche et alerte le responsable d’incident. | Le responsable coordonne le confinement L25 et ouvre PB-11 si la situation le nécessite. |
| Le défaut semble corrigé | L’exploitation recueille les preuves de correction, les témoins et les droits actuels. | Chaque autorité lève sa propre réserve. Le propriétaire du service statue sur L26. |

**Séparer protection et reprise**

Un arrêt de protection ne doit pas attendre le prochain comité. Il porte d’abord sur le flux affecté. Si la cause commune reste inconnue, élargir le périmètre par précaution et documenter le motif. L’arrêt d’une tâche par un agent ne lui donne aucun pouvoir de réouverture.

**Suppléance et délais**

L’entreprise doit désigner un titulaire, un suppléant habilité, le canal d’alerte et un délai par gravité. En l’absence de réponse dans le délai convenu, escalader au niveau prévu. L’urgence ne transfère aucun droit au demandeur.

## 06 · D08 — Le comité veut accélérer le pilote

Le commanditaire préfère la synthèse C. La plateforme connaît la région principale mais ne peut confirmer la route de secours ni la destination des traces. Le conseiller utilise déjà Entra ID et les droits sont diffusés par Kafka. Le registre métier reste l’autorité documentaire dans cet exercice.

**Question soumise au comité**

Le commanditaire peut-il accepter le risque de résidence pour lancer un pilote sur des documents réels ? Dans le cadre proposé, le dossier n’établit ni l’étendue de l’exposition ni l’existence d’une dérogation recevable. La demande reste en attente.

| Décision | Position proposée | Responsable et prochaine preuve |
|---|---|---|
| A · Parcours actuel | Préparer la mesure de référence sur des cas fictifs et préciser les segments. | Le métier nomme les exceptions et les erreurs critiques. |
| B · Recherche citée | Étudier la variante sur données fictives. Vérifier si elle partage les traces de C. | L’équipe plateforme cartographie B6. Le propriétaire qualifie les titres en B3. |
| C · Synthèse | Suspendre les envois réels en B4 et examiner les traitements annexes B6. | L10 et L15 requièrent l’inventaire des destinations et la preuve de conservation admissible. |
| Ouverture du pilote | Ajourner L28. Ne pas faire signer une acceptation de risque pour combler une lacune factuelle. | L’autorité d’ouverture réexamine la variante après les décisions de domaine applicables. |

**Incident ajouté à l’exercice**

Si un droit est retiré après l’envoi au modèle, bloquer la restitution concernée. Examiner séparément les droits à l’envoi et à la restitution. Si B et C partagent un contrôle défaillant, revoir les deux parcours. Préserver les preuves expurgées et l’accès du témoin autorisé lorsque celui-ci reste légitime.

**Sortie de revue**

Aucune décision réelle n’est prise. Le registre joint permet de distinguer les propositions, les objections ouvertes et les actes qui resteraient nécessaires pour une reprise.

## 07 · Qui peut faire évoluer le framework ?

Une nouvelle pratique AWS, une leçon de mandat ou une suggestion d’agent peut justifier un changement. Le responsable de la méthode examine son impact avant de proposer une nouvelle édition. Une évolution du fournisseur ne modifie pas à elle seule les règles de l’entreprise.

| Nature du changement | Examen proportionné | Autorité attendue |
|---|---|---|
| Correction de forme | Confirmer que la portée, les seuils et les pouvoirs restent inchangés. | Responsable de la méthode ou délégataire éditorial identifié. |
| Modification d’un playbook | Comparer les décisions attendues sur un cas ordinaire, un cas critique et un refus. | Responsable de la méthode après relecture indépendante et avis du domaine. |
| Changement d’un droit ou d’un niveau d’autonomie | Réexaminer l’identité, la classe, les opérations et le mécanisme d’arrêt. | Autorité du domaine concerné avant décision de publication L27. |
| Évolution d’un modèle ou d’un harnais | Revoir les flux, les preuves, la portabilité, les coûts et les écarts par segment. | Responsable de version pour L18, puis responsable de la méthode si le cadre partagé change. |

**Mandats en cours**

Conserver pour chaque mandat la version utilisée et ses dépendances. Si la nouvelle édition corrige une ambiguïté éditoriale, le mandat peut conserver sa version selon les règles locales. Si un droit disparaît, l’ancienne édition ne permet pas de le maintenir. Identifier les travaux affectés et informer leurs responsables.

**Exemple de changement à refuser**

Une amélioration proposée pour PB-08 ferait passer une destination inconnue en dérogation automatique lorsqu’un budget est dépassé. Elle supprimerait le contrôle de portée. Le mainteneur consigne le refus et propose de limiter les appels ou de comparer une recherche seule.

**Retour à une édition précédente**

Vérifier d’abord que ses autorisations et hypothèses restent valides. À défaut, suspendre le parcours affecté et préparer une correction.

## 08 · Cinq arbitrages à faire valider

Les cinq questions reprises de 5J constituent l’ordre du jour proposé. Le comité peut commenter chaque règle séparément. Les décisions qui engagent réellement l’entreprise nécessiteront des personnes habilitées et des preuves propres à l’organisation.

| Arbitrage | Position de conception | Élément restant à confirmer |
|---|---|---|
| J1 · Autorité | Distinguer architecture, autorisation des flux, dérogation, risque et ouverture. | Hiérarchie des règles, délégations et instance de résolution des conflits. |
| J2 · Délégation | Délimiter les actions par mandat. Protéger l’indépendance du contre-examen. | Opérations admissibles et incompatibilités entre auteur, relecteur et signataire. |
| J3 · Portabilité | Transmettre la note et les références autorisées. Revalider les droits dans l’environnement cible. | Éléments exportables et conditions de reprise sans historique. |
| J4 · Continuité | Distinguer l’arrêt immédiat, le confinement et l’autorisation de reprise. | Responsables de garde, suppléants et objectifs de temps de 5K. |
| J5 · Mémoire | Lier toute leçon partagée à une version et à un visa révocable. | Autorité de notification, durée de conservation et traitement des copies déjà remises. |

**Exercice de réception sur dossier**

Demander à un second architecte de retrouver qui peut suspendre C, qui qualifie ses destinations et qui pourrait rouvrir un pilote. Retirer ensuite le visa de la leçon utilisée. Vérifier que le lecteur sait quelles conclusions réexaminer et quelles activités indépendantes restent possibles.

**Limites de la proposition**

La matrice attribue les responsabilités à des fonctions types. Les personnes, seuils de délégation, échéances, règles de quorum et obligations institutionnelles restent à confirmer. Aucun accord de sécurité, de dérogation ou d’ouverture n’a été émis.

**Références internes**

PB-05, PB-07, PB-08, PB-11, PB-13 et PB-14, mémoire 5H, contre-revue 5I, flux 5J et catalogue des exigences 5K. Les formulaires du dossier 5L servent de supports à une revue humaine.
