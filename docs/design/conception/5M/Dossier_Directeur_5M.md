# Atelier Architecte IA · Dossier directeur

**Révision 6B** — Pour la portée des avis, les options D01 et D08 et la publication des leçons, consulter les [arbitrages 6B](../6B/Arbitrages_6B.md).

Version documentaire 0.35 · Chantier 5M · 29 décembre 2026 · Pour revue

## 01 · Une décision à la fois

Une équipe demande un assistant pour aider ses conseillers à retrouver la procédure applicable. Doit-elle améliorer la recherche existante, ajouter une synthèse ou financer un pilote ? Ces choix n’engagent ni le même budget ni les mêmes données. L’architecte doit les instruire séparément.

**Finalité de l’atelier**

Aider l’architecte senior IA à formuler la décision, comparer des solutions réalistes et remettre au décideur un avis traçable. Le dossier doit rester compréhensible par une seconde équipe, y compris si l’outil utilisé pour le préparer change.

| Point de départ | Travail de l’architecte | Condition de sortie |
|---|---|---|
| Demande imprécise | Clarifier le bénéficiaire, la décision attendue, la situation actuelle et l’erreur la plus grave. | Le commanditaire reconnaît la question et les limites de l’étude. |
| Choix à instruire | Identifier les contraintes, éliminer les options interdites et tester les hypothèses qui pourraient inverser le choix. | Les options restantes ont des preuves comparables ou un protocole de comparaison. |
| Avis à remettre | Présenter la recommandation, le meilleur argument adverse, les risques et la prochaine décision. | Le décideur sait ce qu’il peut autoriser et ce qui reste à établir. |
| Résultat à revoir | Relier l’effet observé à la décision, à sa version et à la population étudiée. | Une leçon peut être proposée avec ses limites et ses droits de partage. |

**Recommandation pour le cas fictif D08**

Préparer la comparaison du parcours actuel avec une recherche qui indique la source et la version. Garder la synthèse comme option à instruire. Reporter toute ouverture sur données réelles tant que les droits et les destinations applicables ne sont pas établis.

**Statut de l’édition**

Ce document est le point d’entrée de la conception. Les prototypes historiques restent des études exploratoires. Aucun produit, déploiement ou engagement de service n’est approuvé par cette édition.

## 02 · Les six missions du poste senior

Le poste de référence retenu dans les échanges est celui d’architecte senior IA nº 36706, dans le périmètre Marchés des capitaux et Gestion de patrimoine. L’atelier regroupe les responsabilités en six missions. Plusieurs peuvent s’appliquer à une même décision.

| Mission | Question à résoudre | Livrable principal |
|---|---|---|
| M1 · Concevoir | Quelle part du travail confier à la recherche, aux règles, à un modèle ou à une personne ? | Parcours nominal et dégradé, responsabilités et limites de l’autonomie. |
| M2 · Faire évoluer les références | Quelle partie de la solution peut être réutilisée ailleurs et dans quelles conditions ? | Référence candidate, contre-exemple et contrôle de conformité proposé. |
| M3 · Orienter les choix | Quelle option convient compte tenu du patrimoine, des droits, du coût et de la réversibilité ? | Décision d’architecture motivée ou grille de comparaison si les preuves manquent. |
| M4 · Accompagner la réalisation | Comment passer d’un essai à une version exploitable et réversible ? | Protocole, revue des intégrations et avis de préparation à l’ouverture. |
| M5 · Maîtriser les risques | Quels contrôles faut-il établir dès le cadrage et maintenir pendant l’exploitation ? | Carte des risques, traitements, preuves et conditions de suspension. |
| M6 · Développer la pratique | Comment transmettre les limites de l’IA et tirer parti des résultats réellement observés ? | Note métier, analyse de changement et leçon transférable sous conditions. |

**Frontière avec le poste en chef**

Le poste nº 33776 correspond à une responsabilité plus large de stratégie et de portefeuille. Le cadre prévoit une extension pour instruire ces questions sous mandat distinct. Une proposition de référence locale ne devient pas une norme de l’institution par simple réutilisation.

**Qualité du rapprochement**

Une annonce publique concorde avec les six axes. Elle n’affiche pas le numéro 36706. Le rattachement du numéro repose sur les échanges antérieurs. La rubrique Sources précise cette limite. Les livrables et les codes de l’atelier sont des propositions de conception.

## 03 · Architecture d’ensemble

L’atelier organise le travail autour d’une décision. Le mandat définit les limites. Les références structurent l’analyse. Les pièces autorisées soutiennent les avis. La décision et les résultats alimentent une mémoire soumise à des règles de réutilisation.

**Vue de la revue**

1. Le commanditaire confirme la question. L’architecte prépare un plan de revue.
2. Les références et les preuves éclairent des avis distincts. Le relecteur indépendant examine les faits sans recevoir les conclusions initiales.
3. Le décideur statue sur la base de la note. Les résultats conduisent à maintenir, revoir ou retirer la décision.

**Trois responsabilités à préserver**

Le framework définit les questions, les critères et les formes de livrables. L’environnement de travail facilite la consultation et la préparation des avis dans la mesure permise. L’entreprise nomme les autorités, contrôle les accès et approuve les décisions dans leur périmètre.

**Deux circuits séparés**

Le circuit de l’architecte traite les preuves nécessaires à la revue. La solution étudiée traite les demandes de ses utilisateurs. Dans D08, un résultat expurgé et autorisé peut rejoindre la revue par le flux C1. Les demandes, traces et documents réels restent soumis à leurs propres droits.

**Décision de conception encore ouverte**

Le choix du support de référence, du mode de coordination et de la persistance doit être instruit à partir des contraintes réelles. Les fonctions représentées peuvent être assumées par des personnes ou des outils déjà présents.

## 04 · Choisir le parcours de travail

L’architecte part du résultat demandé. Les quatorze playbooks forment un répertoire dans lequel il sélectionne les étapes utiles. Un parcours peut s’arrêter dès que l’information permet de décider ou qu’une réserve empêche d’aller plus loin.

| Entrée | Playbooks à examiner | Sortie ou bifurcation |
|---|---|---|
| Un besoin métier | PB-01 · Opportunité et PB-02 · Solution | Conserver l’existant si les critères sont satisfaits. Sinon, comparer des variantes. |
| Une décision technique | PB-03 · Technologie, PB-04 · Recherche augmentée et PB-05 · Autonomie | Distinguer la génération, la sélection d’une action et les droits nécessaires pour l’exécuter. |
| Une proposition à éprouver | PB-06 · Expérimentation, PB-07 · Revue et PB-08 · Risques | Fixer les critères avant la comparaison. Revenir sur PB-08 dès qu’un flux ou un usage change. |
| Une demande d’ouverture ou un incident | PB-09 · Mise en service et PB-11 · Incident | Séparer l’ouverture initiale, l’arrêt de protection et la reprise après correction. |
| Une pratique à faire évoluer | PB-10 · Référence, PB-12 · Veille et PB-14 · Capitalisation | Proposer une révision avec preuve, limites et responsable. Vérifier les droits de partage. |
| Une question d’autorité | PB-13 · Gouvernance | Identifier le signataire, les décisions préalables et les bornes de délégation. Le portefeuille exige un mandat distinct. |

**Choisir les expertises**

SOL et ENT examinent la solution et le patrimoine. SEC, DATA et DIST instruisent les droits, les données et la cohérence. IA et RESP étudient l’évaluation et les impacts. AWS, OPS et FIN examinent la plateforme, la continuité et le coût. REX conduit la contre-revue indépendante.

Chaque intervention répond à une question susceptible de modifier la recommandation. Si deux avis s’opposent, préciser le fait qui les départagerait. En l’absence de fait nouveau, remonter le désaccord avec ses conséquences.

## 05 · Composer avec les choix de l’entreprise

Avant d’ajouter une technologie, établir ce que l’entreprise utilise, impose, autorise ou prévoit de retirer. Pour chaque choix, nommer le propriétaire, l’environnement, les usages admis, l’échéance et les exceptions. Une préférence d’équipe ne suffit pas à établir une obligation.

| Décision | Position de départ | Preuve à obtenir |
|---|---|---|
| Identité et droits | Dans D08, conserver Entra ID pour l’identité et le registre métier pour la décision documentaire. | Montrer ce qui arrive si le droit change en session, y compris avant l’exposition d’un titre. |
| Distribution | Conserver Kafka local comme hypothèse. Vérifier l’ordre des événements et le comportement pendant un retard. | Distinguer convergence de la projection et validité de l’accès courant. |
| Architecture AWS | Examiner le socle Well-Architected. Ajouter les Lens générative et agentique selon le comportement de la cible. | Consigner les questions retenues, les exclusions, l’édition et les preuves pour chaque variante. |
| Choix du modèle | Examiner les services et modèles admis, dont Bedrock et les options Claude ou OpenAI selon le contexte. | Qualifier le modèle précis, la voie d’accès, les régions, le repli, les coûts et le cycle de vie. |
| Environnement de travail | Étudier Claude Code, GitHub Copilot et les possibilités d’exécution gérée avec AgentCore. | Éprouver chaque option sur la reprise du mandat, les accès, la portabilité et l’effort humain. |

**Évolution vers d’autres fournisseurs**

Conserver la question métier et les critères de décision. Pour chaque fournisseur, refaire l’examen du modèle, de la localisation, des traces, des engagements et du retrait. Vérifier la comparabilité des mesures avant de classer les options. Une autorisation liée à une destination reste limitée à celle-ci.

**Quand s’arrêter**

Si les règles ou la recherche seule satisfont le besoin, expliquer le choix et le signal qui justifierait de rouvrir l’analyse. Documenter également le coût d’une complexité évitée lorsqu’il peut être estimé.

## 06 · D08 — Une revue de bout en bout sur dossier

Une équipe souhaite aider des conseillers à trouver la procédure applicable aux exceptions. Elle conserve son identité fédérée et son bus d’événements local. Elle suppose un traitement au Canada. Cette hypothèse appartient au cas fictif.

**Question soumise au commanditaire**

Quelle comparaison préparer avant de demander un pilote ? L’équipe ne dispose encore ni des temps de référence par segment ni d’une preuve complète sur le traitement des traces et des replis.

| Variante | Ce qui peut être préparé | Ce qui empêcherait de conclure |
|---|---|---|
| A · Parcours actuel | Définir les cas courants, les exceptions et les versions applicables avec le métier. | Une population non comparable ou un dénominateur qui omet les reprises. |
| B · Recherche citée | Décrire le parcours sur pièces fictives. Vérifier les droits sur titres, extraits et documents. | Une projection obsolète utilisée seule pour autoriser la lecture ou une trace commune non qualifiée. |
| C · Synthèse citée | Concevoir le test du gain additionnel par rapport à B, à documents et utilisateurs comparables. | Une destination de secours inconnue, une exposition après retrait ou une réponse critique non étayée. |

**Exemple de traçabilité**

Le métier demande une aide sur les exceptions. M5 conduit à PB-08. Le flux B4 concerne l’envoi au modèle et B6 les traces. K10 porte sur les destinations, K15 sur les preuves de traitement. L10 et L15 identifient les autorités attendues. L28 reste à instruire avant toute ouverture.

**Objection qui peut changer la recommandation**

La recherche B pourrait envoyer les mêmes traces que la synthèse C. Demander à la plateforme la carte des destinations communes. Si cette dépendance existe, étendre la réserve à B. Si elle est exclue et que les autres droits sont établis, examiner B séparément.

**Résultat actuel**

L’étude des variantes fictives peut être proposée. Aucun avantage mesuré, transfert réel, accord de dérogation ou lancement de pilote ne résulte de ce scénario.

## 07 · Contrôles, décisions et mémoire

Un avis doit expliquer ce que l’équipe sait, ce qu’elle suppose et ce qui reste indéterminé. Un seuil manquant ou une preuve inaccessible rend la conclusion concernée indéterminée. L’architecte indique alors ce qui peut continuer et qui doit fournir le complément.

| Domaine | Question de revue | Preuve de sortie attendue |
|---|---|---|
| Qualité de la décision | Un collègue retrouve-t-il les faits, les objections, les options et le décideur ? | Reprise sans historique de conversation et vérification des droits. |
| Qualité de la solution | Le parcours répond-il aux exceptions et sait-il s’abstenir ? | Résultats par segment, erreurs critiques, citations et cas sans réponse. |
| Continuité et économie | Que reste-t-il lorsque le modèle ou le registre tombe en panne ? | Témoins autorisé et révoqué, mode réduit, coût par résolution utile et limites de charge. |
| Gouvernance | Quel acte est demandé et qui peut le signer ? | Délégation applicable et preuve distincte pour l’architecture, le transfert, le risque et l’ouverture. |
| Mémoire | Une leçon reste-t-elle valide et partageable ? | Source datée, portée, destinataire et date de fin du visa. |

**Un précédent ne vaut pas autorisation**

Dans l’exemple TR-01, D08 peut reprendre la question de la révocation. Le visa de D03 ne couvre pas ce nouveau mandat. Si une leçon est partagée, l’autorité habilitée valide sa version expurgée et l’équipe cible confirme sa pertinence.

**Maîtriser les changements**

Une évolution de modèle, de prompt, de règle ou d’outil impose de vérifier les décisions dépendantes. La veille ouvre une analyse. La publication d’une nouvelle référence relève du responsable habilité après revue. Un retrait de droit produit ses effets même si l’équipe conserve une édition antérieure du dossier.

## 08 · Décisions ouvertes et prochaine revue

Le périmètre métier est suffisamment défini pour organiser une revue de conception. Les responsables réels, les seuils et les choix d’environnement restent à confirmer avant d’envisager une réalisation.

| Question ouverte | Interlocuteur proposé | Preuve attendue |
|---|---|---|
| Le mandat couvre-t-il les responsabilités locales attendues ? | Commanditaire et architecte | Libellé de l’offre ou fiche de rôle validée, complété par les délégations internes. |
| Les contraintes existantes sont-elles exactes ? | Responsables des données et systèmes | Inventaire des sources faisant autorité et des usages permis par flux. |
| Comment qualifier un résultat utile ? | Métier, évaluation et exploitation | Population, erreurs critiques, seuils et coût complet convenus avant essai. |
| Comment vérifier une réalisation ? | Responsables techniques et relecteur | Version examinée, lien entre conception et preuves, écarts et conditions de reprise. |
| Qui maintient la méthode ? | Responsable de la pratique | Propriétaire, circuit de révision, règles de partage et notification de retrait. |

**Prochaine revue proposée**

Confier D08 et le dossier directeur à un autre architecte sans historique de conversation. Lui demander de formuler la décision, de choisir ses playbooks et de justifier le report de C. Modifier ensuite un droit commun à B et C. Vérifier quelles conclusions il rouvre et quelles autorités il sollicite.

**Sources et limites**

Le cadrage métier reprend les échanges des 15, 17 et 29 décembre 2026 et le document Métier de l’atelier. L’annonce publique « Architecte AI » de la Banque Nationale diffusée par Emplois.ca le 17 novembre 2026 a été consultée le 29 décembre. La matrice jointe en distingue les thèmes et les propositions propres au framework.

Les études 5G à 5L précisent les choix de modèles, la mémoire, le parcours de décision, les flux, les critères de qualité et les responsabilités. Les annexes de 5M permettent d’examiner les liens entre ces éléments et les six missions.
