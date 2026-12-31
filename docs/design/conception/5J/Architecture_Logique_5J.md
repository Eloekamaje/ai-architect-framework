# Architecture logique intégrée du framework
Atelier Architecte IA · 5J · Proposition pour revue · 29 décembre 2026

## 01 · Ce que le framework apporte à l’architecte

Un architecte doit pouvoir commencer une revue avec son équipe, la poursuivre dans un outil autorisé et la présenter au comité sans perdre les raisons du choix. Le résultat attendu est un dossier de décision dont les preuves et les limites restent compréhensibles lorsque l’outil change.

**Orientation proposée**

Le framework porte la méthode de travail. L’environnement d’exécution, aussi appelé harnais, fournit les moyens de l’appliquer. Les autorités de l’entreprise conservent la maîtrise des accès, des règles et des décisions. Le choix d’un outil dépendra de sa capacité à respecter cette répartition.

| Question | Responsable proposé | Trace attendue |
|---|---|---|
| Que cherchons-nous à décider ? | L’architecte reformule la demande avec le commanditaire. | Mandat confirmé, responsable, périmètre, exclusions et critères métier. |
| Comment instruire le choix ? | L’architecte applique les playbooks et mobilise les expertises pertinentes. | Plan de revue, options, hypothèses et conditions d’arrêt. |
| Que peut-on consulter ou transmettre ? | Les autorités des données et des accès se prononcent pour chaque usage. | Référence de la règle en vigueur, portée, destination et durée. |
| Qui engage l’entreprise ? | Le décideur habilité tranche dans son périmètre. Le responsable du risque accepte les réserves qui lui reviennent. | Décision datée, objections conservées et condition de réexamen. |

**Cas directeur D08**

Une institution fictive étudie un assistant de consultation pour ses conseillers. L’outil qui aide l’architecte à comparer les options et l’assistant destiné aux conseillers ont des utilisateurs, des données et des autorisations distincts. L’approbation de l’un ne couvre pas l’autre.

**Portée du dossier**

Cette proposition relie la mémoire du chantier 5H au comportement défini en 5I. Elle décrit des responsabilités et des échanges attendus. L’entreprise devra encore confirmer ses autorités, ses objectifs de service et ses choix techniques.

## 02 · Vue logique et frontières de responsabilité

Une fonction logique exprime un travail à accomplir. Plusieurs fonctions peuvent rester manuelles ou être prises en charge par un même environnement. Le schéma se lit de la demande vers la décision, avec une branche dédiée aux preuves.

**Vue d’ensemble**

1. Le commanditaire formule le mandat. L’architecte et le coordinateur déterminent les questions à résoudre.
2. Le cadre de travail fournit les playbooks et les critères. Les autorités de l’entreprise établissent les droits et les sources admissibles.
3. Le harnais choisi facilite la préparation des avis. Le dossier de décision rassemble les preuves recevables et les réserves.
4. Le décideur statue. Les résultats observés peuvent conduire à une nouvelle revue selon les règles de mémoire de 5H.

**Ce que l’architecte doit pouvoir vérifier**

Pour chaque conclusion, retrouver la question d’origine, la preuve autorisée, les hypothèses, l’avis contradictoire et l’identité de l’autorité qui a tranché. Une preuve devenue inaccessible impose de réexaminer la conclusion concernée.

**Ce qui reste interchangeable**

L’équipe peut changer d’environnement si elle conserve les restrictions, les références et les décisions en vigueur. La vue ne prescrit ni moteur d’orchestration dédié, ni base centralisée, ni service distinct pour chaque expertise.

## 03 · Les fonctions et leurs échanges

Chaque échange a un destinataire et un usage. L’équipe transmet le minimum utile à la prochaine décision. Le dossier de mandat conserve les liens vers les sources autorisées, sans exiger une copie intégrale de leur contenu.

| Fonction | Informations nécessaires | Résultat et destinataire |
|---|---|---|
| Cadrage métier | Demande, situation actuelle, coût de l’erreur, responsable et exclusions. | L’architecte remet au commanditaire une question de décision et une référence de comparaison. |
| Contexte d’entreprise | Solutions imposées, exceptions, classifications et autorités reconnues. | Le coordinateur reçoit les contraintes confirmées et les points à instruire. |
| Parcours de revue | Mission, inconnues décisives et motifs de suspension. | L’architecte examine les playbooks proposés et la raison de chaque expertise. |
| Qualification des preuves | Source, version, date, classe, droit courant et finalité. | Chaque expert reçoit la pièce admise, un extrait autorisé ou un constat d’indisponibilité. |
| Analyse et contre-revue | Question précise, options et faits recevables. | L’architecte reçoit des avis séparés. Le relecteur indépendant ne reçoit pas les conclusions initiales. |
| Arbitrage et décision | Désaccords, preuves manquantes, impact par option et risque résiduel. | Le décideur reçoit une note motivée. Sa réponse précise la portée et les conditions de révision. |
| Mémoire et retour | Décision effective, population, période, résultat et limites. | Le responsable du mandat prépare une leçon candidate. Un partage exige son propre accord. |

**Exemple d’échange minimal**

DIST reçoit la question « Que voit un conseiller pendant le retard de la projection ? », le scénario fictif et les instants à comparer. L’expert indique ce qui reste indémontré et propose un test. Il n’a besoin ni du dossier client ni d’une autorisation de modifier Kafka.

## 04 · Où s’arrête le rôle du harnais ?

Le même mandat doit pouvoir être instruit avec un atelier humain, un assistant interactif ou un environnement géré. Pour chaque capacité, l’équipe doit préciser ce qui relève de la méthode, ce qui peut être délégué et ce qui reste sous autorité de l’entreprise.

| Capacité | Cadre méthodologique | Moyen envisagé et limite |
|---|---|---|
| Organiser les travaux | Critères de sélection des 14 playbooks et règles de reprise. | Le harnais peut répartir les tâches. L’architecte confirme le périmètre et les coûts acceptables. |
| Mobiliser un expert | Question, pièces minimales, résultat attendu et indépendance. | Une personne ou un agent peut rendre un avis. La disponibilité d’un outil ne crée pas un droit. |
| Utiliser une source | Provenance, classe, fraîcheur et destination exigées. | La source et le dispositif d’accès de l’entreprise contrôlent l’usage. Un refus doit rester effectif quel que soit le client. |
| Choisir un modèle | Critères de qualité, coût, région, repli et réévaluation. | La plateforme présente les modèles qualifiés. L’expert ne peut substituer seul un modèle hors périmètre. |
| Reprendre une session | Note de reprise, positions ouvertes et dépendances. | L’historique du harnais peut faciliter le travail. La décision applicable reste dans le référentiel désigné. |

**Options à étudier**

Claude Code et GitHub Copilot, dont la CLI, sont des pistes pour le poste de l’architecte. Sur AWS, AgentCore est une piste pour une exécution gérée et des contrôles partagés. Ces options peuvent se compléter. Leur évaluation devra porter sur les mêmes scénarios de retrait, de reprise et de preuve.

**Clarification de l’historique**

La préférence pour OpenCode et le moteur local évoqués dans l’ancienne note ADR-05A relèvent des explorations. Ils ne constituent pas la trajectoire proposée en 5J. Toute capacité supplémentaire devra répondre à une lacune démontrée lors de la revue.

## 05 · Deux circuits de données dans D08

Le circuit de revue aide l’architecte à décider. Le circuit métier décrit la future consultation d’un conseiller. La frontière entre les deux empêche qu’une autorisation de conception soit interprétée comme un accès à des documents réels.

**Circuits et point de passage**

1. Revue de l’architecte. Un scénario fictif et les contraintes déclarées alimentent les expertises puis la note de décision.
2. Consultation du conseiller. La cible envisagée contrôle les droits avant d’exposer un titre, un extrait ou une réponse.
3. Passage éventuel. Seul un résultat de test autorisé et expurgé peut rejoindre le dossier de revue après contrôle de sa destination.

| Frontière | Question déterminante | Si la réponse manque |
|---|---|---|
| Identité et contenu | Le registre métier confirme-t-il le droit courant du conseiller sur cette pièce et ses métadonnées ? | Retenir le contenu protégé. La connexion Entra ID ne suffit pas à établir ce droit. |
| Lecture et inférence | La classe permet-elle cet envoi à ce modèle, dans les régions prévues, y compris le repli ? | Suspendre l’envoi. Examiner la recherche seule selon ses propres droits. |
| Réponse et conservation | Qui pourra relire les traces, résumés et résultats, pour quel usage et jusqu’à quand ? | Ne pas constituer de mémoire facultative. Faire arbitrer les obligations de preuve. |

**Règle propre à l’exercice**

D08 suppose que les traitements concernés doivent rester au Canada. Cette hypothèse sert à examiner les flux et à demander des preuves. Elle ne préjuge d’aucune politique réelle de l’institution ni de la disponibilité régionale d’un service.

## 06 · D08 — Le droit change pendant la session

Le registre métier fait autorité dans l’exemple. Kafka transmet les changements à une projection de recherche. Deux conseillers fictifs possèdent initialement le même droit. Le premier le perd alors que la synchronisation est interrompue. Le second sert de témoin.

**Chronologie à examiner en comité**

1. Le responsable habilité retire le droit du premier conseiller au registre. La projection peut encore indiquer un accès.
2. Une nouvelle recherche arrive. La cible vérifie le droit courant avant de rendre visible un résultat protégé.
3. Si le retrait est confirmé, la cible refuse le contenu et interrompt la voie de synthèse concernée. Si le droit est inconnu, aucun contenu protégé n’est restitué.
4. Un contrôle distinct porte sur le témoin. Une indisponibilité générale ne suffit pas à démontrer que la révocation a été appliquée.

**Cas plus difficile**

Si le retrait survient après l’envoi autorisé au modèle, arrêter la restitution concernée et déterminer ce qui a déjà été exposé. Un blocage tardif ne retire pas une donnée déjà transmise. L’équipe sécurité examine les traces admises et qualifie l’événement selon les règles applicables.

**Ce que le comité doit demander**

Une chronologie expurgée reliant retrait, contrôle, éventuel envoi au modèle et restitution, avec la version des droits et le résultat du témoin. Un retard de propagation seul ne démontre ni fuite ni absence de fuite.

**Portée de l’exercice**

Ce scénario reprend la question du test TR-01. Sa réutilisation dans D08 reste soumise à un accord distinct. Aucun incident réel, droit d’accès ou résultat d’essai n’est présumé.

## 07 · Défaillances et conditions de reprise

Une suspension s’applique à la plus petite portée que l’équipe peut justifier. Si la dépendance commune touche toutes les variantes, le coordinateur étend la suspension au mandat concerné. La reprise exige une preuve nouvelle.

| Situation | Ce qui s’arrête ou continue | Autorité et preuve de reprise |
|---|---|---|
| Registre de droits inaccessible | Bloquer la lecture protégée pour B et C. Poursuivre l’analyse sur documents fictifs. | Responsable des habilitations. Preuve de droit courant et contrôle du témoin. |
| Kafka en retard | Écarter la projection comme seule preuve de droit. Une consultation directe reste envisageable si elle est autorisée. | Propriétaire du registre et équipe de distribution. Réconciliation des versions et essai de retrait. |
| Route de synthèse non admise | Suspendre C. Conserver l’étude de B si ses flux sont recevables. | Propriétaire des données et plateforme. Liste complète des destinations, y compris les traces et le repli. |
| Modèle retiré ou prompt modifié | Rouvrir les résultats dépendants. Conserver leur contexte historique. | Équipe d’évaluation. Campagne comparable et nouvelle qualification selon 5G. |
| Harnais indisponible | Reprendre manuellement avec les pièces encore autorisées. Suspendre la consultation si le contrôle d’accès dépend du harnais absent. | Architecte et propriétaire des accès. Note de reprise datée et droits revérifiés. |
| Preuve contradictoire ou visa expiré | Écarter la conclusion affectée et signaler les décisions qui s’y appuient. | Autorité de la preuve ou du partage. Nouvelle version recevable et réexamen documenté. |

**Seuil d’escalade**

Une exposition réelle déclenche le parcours incident PB-11. Le responsable désigné décide du confinement et des conditions de reprise. L’avis d’un expert ne suffit pas à rétablir l’accès.

## 08 · Décisions à soumettre au comité

Pour D08, la proposition reste de préparer une comparaison sur documents fictifs entre A, le parcours existant, et B, la recherche avec source et version. C, la synthèse citée, demande une justification additionnelle de sa valeur et de ses destinations. Aucun pilote réel n’est autorisé par ce dossier.

| Décision de conception | Proposition de travail | Question à trancher |
|---|---|---|
| J1 · Autorité | Garder les décisions dans le référentiel désigné et conserver les avis minoritaires. | Qui tranche un conflit entre une règle locale et une politique d’entreprise ? |
| J2 · Délégation | Donner à l’expert une question circonscrite et les seules pièces admissibles. | Quand une personne indépendante doit-elle assurer la contre-revue ? |
| J3 · Portabilité | Conserver le mandat et les motifs de décision lors d’un changement d’outil. | Quels éléments sont exportables et lesquels doivent être consultés à nouveau ? |
| J4 · Continuité | Prévoir une reprise manuelle lorsqu’elle garantit les mêmes restrictions. | Quel délai de reprise le métier accepte-t-il et quelle preuve exige-t-il ? |
| J5 · Mémoire | Réexaminer les dépendances quand un visa, une source ou une décision change. | Qui alerte les équipes touchées et qui suit les copies déjà remises ? |

**Exercice de revue sans implémentation**

Confier la reprise de D08 à un second architecte sans historique de conversation. Lui demander de retrouver la question, les options admissibles, la raison du blocage de C et le décideur attendu. Retirer ensuite une preuve et lui faire identifier les conclusions à réexaminer.

**Suite proposée pour 5K**

Exprimer les exigences non fonctionnelles par scénario. Pour chacune, préciser population, mesure, seuil à faire approuver, responsable, preuve et comportement en cas d’échec. Commencer par la révocation, la confidentialité, la reprise et le coût d’une revue.

**Références internes**

Matrice des missions et expertises, classification par flux, PB-07, PB-08, PB-11, PB-13, PB-14, étude ModelOps 5G, mémoire 5H et cas D08 de l’architecture cognitive 5I.
