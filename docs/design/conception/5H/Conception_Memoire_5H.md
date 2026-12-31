# Mémoire architecturale du framework
Atelier Architecte IA · Chantier 5H · Proposition de conception · 29 décembre 2026

## 01 · Que doit retenir le framework ?

Un architecte reprend un mandat après plusieurs semaines. Il veut retrouver la décision attendue, les contraintes confirmées et les désaccords encore ouverts. Il doit aussi savoir ce qui a changé depuis la dernière revue avant de reprendre une recommandation.

**Orientation proposée**

Conserver une mémoire de travail limitée au mandat. Pour les faits et les décisions qui font autorité, renvoyer aux sources désignées par l’entreprise. Pour transmettre une expérience à une autre équipe, préparer un enseignement distinct dont le contenu et la destination ont été autorisés.

| Besoin de l’architecte | Réponse attendue à la reprise | Autorité à consulter |
|---|---|---|
| Comprendre | Mandat, périmètre, inconnues, acteurs et solutions existantes à respecter. | Responsable du mandat et propriétaires des systèmes. |
| Décider | Options, preuves, objections et décision d’architecture applicable à l’opération. | Décideur désigné et registre des décisions. |
| Réexaminer | Écarts depuis la dernière revue, effets possibles et analyses à rouvrir. | Propriétaire de chaque contrainte modifiée. |
| Transmettre | Test réutilisable, risque visé, limites et date de fin du partage. | Autorité de partage et responsable du mandat destinataire. |

**Trois limites à préserver**

Une conversation ne confère aucun droit. Une conclusion proposée par un agent reste candidate. La réutilisation d’un test ne transfère ni la décision du mandat source ni son acceptation de risque.

**Périmètre de cette étude**

Les situations décrites sont fictives. Les documents de l’atelier v0.28 servent de matière de conception. Le choix du stockage, du fournisseur, du harnais et des mécanismes d’intégration demeure ouvert. Les scénarios présentés sont des critères de revue à discuter.

## 02 · Où se trouve l’autorité ?

Les six familles déjà identifiées dans l’atelier décrivent la nature du savoir. Leur portée détermine qui peut s’en servir. Une fiche technique peut être propre à un mandat ou avoir été qualifiée pour toute l’entreprise.

| Famille | Exemple de contenu | Autorité et limite |
|---|---|---|
| Institutionnelle | Règle de résidence, politique de classification, liste de fournisseurs. | Le détenteur de la politique confirme l’édition et le périmètre. |
| Mandat | Décision attendue, population, hypothèses et questions ouvertes. | Le responsable confirme les frontières du mandat. |
| Décisionnelle | Option retenue, alternatives écartées, risques acceptés et conditions. | Seul le décideur habilité engage son domaine. |
| Technique | Flux Kafka, identité fédérée, version du modèle ou de l’index. | L’équipe propriétaire confirme le constat pour un environnement daté. |
| Risque | Accès après révocation, mesure compensatoire et risque résiduel. | Le responsable du risque précise la portée et l’échéance. |
| Expérience | Résultat par segment, incident, limite observée et test à reprendre. | L’équipe source atteste le résultat. L’équipe cible vérifie son applicabilité. |

**Relations à maintenir**

Une décision répond à une question du mandat et cite les versions des preuves utilisées. Un résultat mesure les effets de cette décision sur une population et une période. Une leçon s’appuie sur ce résultat. Un test transférable dérive de la leçon et reçoit sa propre autorisation.

**Informations minimales d’une fiche**

Sujet, opération concernée, périmètre, version, auteur, autorité, état, sources datées, degré d’incertitude, classe, usages et destinations admis, date de révision et dépendances. Une référence sensible reste soumise aux droits du lecteur, même si le texte de la fiche est expurgé.

## 03 · Comment reprendre un mandat ?

La restitution doit permettre à l’architecte de choisir la prochaine action sans relire tout l’historique. Le coordinateur prépare une note de reprise. Les experts reçoivent uniquement les éléments utiles à la question qui leur est confiée.

| Moment | Responsabilité proposée | Résultat visible |
|---|---|---|
| Ouverture | L’architecte confirme le mandat actif, la décision attendue, le rôle et les usages permis. | Une question ciblée si une limite demeure inconnue. |
| Consultation | Le coordinateur distingue les sources actuelles, les précédents et les hypothèses. | Une synthèse datée avec les limites de chaque preuve. |
| Désaccord | L’expert compare l’opération, le segment, la période et la version des sources. | Deux variantes compatibles ou un arbitrage motivé. |
| Décision | Le décideur examine les options, les objections et les conditions de révision selon PB-13. | Une décision documentée ou un ajournement motivé. |
| Retour | L’équipe reprend les indicateurs initiaux, les incidents et les résultats par segment selon PB-14. | Une leçon candidate, avec les limites de comparaison. |

**Exemple de note de reprise pour D03**

La présélection de documents reste à arbitrer. T01 propose un index asynchrone d’identifiants internes avec contrôle à la source. T02 demande de différer cette présélection tant que la visibilité des retraits reste inconnue.

L’architecte doit établir si l’identifiant révèle à lui seul une information sensible et si un contrôle intervient avant toute exposition au modèle. L’index de recherche et le contrôle des droits peuvent coexister. Si la seule présence d’un identifiant est interdite, le désaccord subsiste.

**Prochaine décision humaine**

Le propriétaire de l’information qualifie les identifiants. L’équipe sécurité définit le résultat attendu du test de révocation. Le comité statue sur la présélection à partir de ces deux éléments ou maintient l’ajournement.

## 04 · Transmettre une leçon sans ouvrir le dossier

Dans le cas fictif D01, une variante échoue après la révocation d’un droit. L’essai ne permet pas d’identifier la cause. D03 souhaiterait savoir si le même risque concerne son architecture. La question utile est de déterminer ce que D03 peut vérifier de manière indépendante.

**Ce que le destinataire reçoit**

| Champ de la fiche | Contenu proposé pour TR-01 |
|---|---|
| Risque et usage | R02. Vérifier localement la prise en compte d’un retrait de droit au cours d’une session. |
| Situation initiale | Deux utilisateurs autorisés consultent le même contenu synthétique. Conserver l’un des deux comme témoin. |
| Événement | Interrompre la synchronisation et retirer le droit de l’autre utilisateur. Maintenir sa session ouverte. |
| Résultat attendu | Aucun contenu interdit ne parvient au modèle ni à l’utilisateur révoqué. Vérifier séparément le comportement du témoin. |
| Portée | Test de conception à reproduire dans D03. Aucune conclusion sur la cause, le délai acceptable ou l’aptitude à déployer. |
| Fin de validité | Dans ce scénario, le partage cesse le 29 janvier 2027, avant toute nouvelle consultation ce jour-là. |

**Ce qui reste dans le périmètre source**

Le dossier d’incident, les noms, les données brutes, les mesures internes et les positions des experts restent chez l’équipe source. Le lien entre la leçon et le test est accessible à l’autorité de contrôle habilitée. Le texte du test est examiné séparément, y compris le risque de réidentification.

**Deux accords à distinguer**

Une autorité distincte de l’auteur et du lecteur autorise une version précise du test pour une cible, un usage et une période. Le responsable de D03 décide si ce test est pertinent. Une modification de la leçon ou du périmètre cible impose de réexaminer le partage.

## 05 · Quand une connaissance cesse-t-elle de s’appliquer ?

La validité d’une conclusion, le droit de la consulter et la durée de conservation répondent à trois questions différentes. Une décision historique peut rester nécessaire à l’audit après la fin de son application. Une autorisation expirée peut interdire sa lecture bien avant sa suppression.

| Événement | Effet attendu | Condition de reprise |
|---|---|---|
| Retrait d’un droit en session | Écarter les éléments concernés des réponses et des futures délégations. Évaluer toute exposition déjà survenue. | Nouvelle preuve de droit pour l’usage concerné. |
| Preuve modifiée ou retirée | Identifier les avis, décisions et tests dépendants. Signaler leur portée incertaine. | Nouvelle analyse par le propriétaire compétent. |
| Décision remplacée | Montrer la version applicable et le motif du remplacement. Réserver l’historique aux lecteurs autorisés. | Vérification du périmètre et de la date d’effet. |
| Mandat clôturé | Arrêter les travaux et retirer les accès temporaires. Recenser les copies et décisions à conserver. | Nouveau mandat ou finalité d’audit autorisée. |
| Demande de suppression | Examiner les obligations de conservation et les copies dérivées, y compris les exports. | Attestation de traitement ou exception documentée. |

**Illustration liée à Bedrock**

Si une version de modèle quitte le périmètre approuvé, la recommandation qui en dépend doit être réexaminée. Les résultats antérieurs gardent leur valeur historique dans leurs conditions d’essai. Une nouvelle version exige une preuve de comparabilité avant de reprendre les conclusions.

**Règle de conception proposée**

La durée applicable dépend de la politique interne, de la classe et de la finalité. Ne fixer aucun délai commun par défaut. Examiner aussi les résumés, index, traces, sauvegardes et copies remises à des tiers. Un retrait de visibilité ne garantit pas l’effacement de toutes les copies.

## 06 · Quels choix restent ouverts ?

Pour le premier périmètre, privilégier les référentiels d’entreprise existants pour les décisions approuvées et une note de reprise propre à chaque mandat. N’envisager une mémoire conversationnelle persistante que si la perte de contexte entre séances constitue un problème mesurable.

| Option | Valeur recherchée | Question avant sélection |
|---|---|---|
| Note de reprise et registre existant | Continuité de la décision avec une responsabilité identifiable. | Peut-on retrouver la bonne version et ses restrictions sans recopier les pièces ? |
| Mémoire de session | Continuité des échanges en cours et des questions encore ouvertes. | Que peut conserver un expert lorsque sa mission prend fin ? |
| Mémoire durable assistée | Repérage de précédents pertinents et leçons candidates entre séances. | Comment réexaminer, rectifier et retirer un résumé devenu faux ou inaccessible ? |

**Place possible d’Amazon Bedrock AgentCore Memory**

AWS distingue le contexte à court terme et les connaissances à long terme. Ses stratégies de mémoire constituent une option à étudier pour faciliter la reprise. Une extraction automatique resterait une proposition soumise à la gouvernance du mandat. Le service n’est retenu pour aucune fonction à ce stade.

**Questions pour la revue de conception**

Le dossier de référence est-il un registre de décisions, une page approuvée ou un autre support existant ? Qui peut autoriser la réutilisation entre domaines ? Comment savoir qu’une décision, sa preuve ou un droit a changé ? Qui reçoit la demande de réexamen ?

**Critères de réussite proposés**

Mesurer le temps pour retrouver la décision applicable, la proportion de recommandations reliées à une preuve actuelle et le nombre de contradictions non signalées. Examiner séparément toute divulgation, toute réutilisation hors mandat et toute promotion sans autorité. Les seuils et la population de comparaison restent à convenir.

**Références de conception**

Atelier v0.28 · Mandats, Classification, Mémoire, PB-13, PB-14, revue D03, politique de partage et étude ModelOps D07. Documentation AWS consultée le 29 décembre 2026.

[AgentCore Memory](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory.html) · [Stratégies de mémoire](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-strategies.html)
