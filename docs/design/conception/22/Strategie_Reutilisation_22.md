# 22 · Quelle fondation pour l’Atelier Architecte IA ?

31 décembre 2026 · 0.67 · Avis de conception à arbitrer

**Recommandation.** Distribuer d’abord une méthode portable avec des compétences au format Agent Skills. Comparer le parcours direct à une configuration AI-DLC sur les mêmes pièces. Garder BMAD comme possibilité de distribution si les équipes l’utilisent déjà. Préserver un dossier indépendant qui permette de changer d’assistant sans perdre les preuves ni les réserves.

L’Atelier doit rendre une recommandation d’architecture vérifiable. Le premier critère de choix est la capacité d’un second architecte à reprendre le dossier et à identifier pourquoi un avis a changé. Le nombre d’agents disponibles apporte peu d’information à cet égard.

**Périmètre.** Étude sur documents et extraits de dépôts. [Inventaire des 24 fichiers](Sources_22.csv) avec empreintes Git des contenus consultés et liens de navigation. Les branches peuvent évoluer. Ces empreintes ne figent pas une distribution complète. Aucun essai d’installation, de permission réelle ou de modèle. Les conclusions relatives aux deux mandats sont des projections de conception. Les verdicts d’acceptation restent ouverts.

## 22A · Trois méthodes, trois usages

### AWS AI-DLC Workflows — première extension à comparer

Le [guide de personnalisation](https://github.com/awslabs/aidlc-workflows/blob/main/docs/harness-engineering/00-overview.md) distingue étapes, agents, périmètres, règles, capteurs et connaissances. La [référence interne](https://github.com/awslabs/aidlc-workflows/blob/main/docs/reference/00-overview.md) décrit le moteur, la compilation du graphe d’étapes, les mécanismes d’interception et les tests. Le dépôt maintient une méthode commune et des adaptations par environnement.

**Essai proposé.** Configurer un parcours restreint « avis d’architecture ». Le premier jalon produit G01 avec périmètre et responsabilité, le deuxième G08 avec options et lacunes, le troisième G09 et une fiche de relève. À la correction EX-17, rouvrir le comparatif en conservant le contexte admissible. Utiliser une règle pour demander une preuve de validité. Vérifier dans le futur essai ce qui est réellement bloqué selon l’hôte et ce qui relève d’une consigne au modèle.

**Motif de rejet.** Si la personnalisation exige de maintenir une copie du moteur, si une étape d’implémentation est imposée au mandat métier ou si une reprise silencieuse perd une réserve, conserver le parcours direct. Ne développer aucun orchestrateur maison avant ce comparatif.

### BMAD — candidat pour une distribution modulaire

Le [guide des modules](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/customize/add-modules.md) décrit un regroupement de compétences avec métadonnées, un agent d’accueil et une gestion des installations et mises à jour. Un module peut provenir d’un dossier local ou d’une référence Git. Les personnalisations ont leur propre emplacement.

**Essai proposé.** Si un environnement utilise BMAD, présenter les compétences de l’Atelier sous forme de module. Vérifier la découverte des compétences, la revue contradictoire, puis la mise à jour et le retrait du module sur un dossier fictif. Tester qu’une désinstallation laisse les preuves lisibles. Un deuxième avis dans une conversation qui a déjà vu la préférence initiale ne satisfait pas AC05.

**Condition d’adoption.** Conserver cette voie si elle réduit l’effort de diffusion et de mise à jour sans dupliquer les règles. Une équipe ayant déjà standardisé BMAD pourrait le tester avant AI-DLC.

### GitHub Spec Kit — outil de développement

[Spec Kit](https://github.com/github/spec-kit) sépare spécifications, plans et tâches. Les extensions et leurs points d’accroche permettent d’ajouter des contrôles. Le manifeste pyproject.toml appartient à son outil de développement. Il ne détermine pas le langage de l’Atelier.

Pour Devin, exiger une chaîne de traçabilité courte. Par exemple, « réviser sans écraser R1 » renvoie à I01, TR26, AC01 et AC13, puis à une preuve de test. Commencer avec les tableaux existants. Envisager une extension Spec Kit seulement si elle détecte un écart que le processus actuel laisse passer. Une deuxième spécification normative divergente serait un coût de maintenance.

## 22B · Un contenu commun et deux environnements

La [spécification Agent Skills](https://agentskills.io/specification) décrit un répertoire avec SKILL.md, métadonnées et ressources complémentaires. Retenir un nom, une description de déclenchement, des entrées et une sortie vérifiable. Lire les ressources à la demande. Préserver les douze compétences du chapitre 15 comme référentiel de conception. Le premier parcours en mobilise un sous-ensemble.

| Activité utilisateur | Fiches du chapitre 15 | Sortie et arrêt |
|---|---|---|
| Cadrer | S01, S02 | G01 avec objectif, erreur critique, exigences, solutions déjà imposées et inconnues. Arrêter si la finalité reste ambiguë |
| Comparer | S05, S07, S08 | G08 avec référence sans IA, alternatives et seuils par segment. Signaler les mesures absentes |
| Contredire et présenter | S09, S11 | G09 avec objection, preuve et réserve. Projet exclusivement |
| Reprendre | S03, S12 | Fiche de relève avec pièces autorisées et conclusion à réexaminer. Revérifier la destination |

**Frontière.** Les fiches métier définissent la méthode. Les adaptateurs [Claude Code](https://code.claude.com/docs/en/skills) et [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) décrivent emplacement, invocation, outils et limites effectivement testées. Le champ allowed-tools est expérimental dans la spécification. Copilot précise que l’absence d’un outil dans cette liste ne garantit pas une demande de confirmation. Conserver les permissions effectives dans l’environnement et les contrôles du service.

**Épreuve de portabilité.** Commencer le dossier dans un hôte et, lors d’un essai autorisé, fournir à l’autre une sélection de pièces synthétiques sans historique de conversation. Comparer l’avis, les preuves, les refus et les questions ouvertes. Répéter dans l’autre sens. Si un hôte est indisponible, enregistrer « non vérifié ». Une telle opération relève d’une qualification distincte de la reprise locale manuelle.

## 22C · Ce que l’on reprend d’AWS

Le [Sample Architecture Review Agent](https://github.com/aws-samples/sample-architecture-review-agent) présente une revue CloudFormation en étapes avec analyse statique, analyse sémantique et enrichissement documentaire. Le client review.py illustre l’invocation distante. Pour l’Atelier, retenir la séparation des constats vérifiables, des interprétations et des recommandations. N’introduire ni identité cloud ni remédiation automatique pour l’exercice local.

**Fiche de constat proposée.** Référence de la règle et de sa version, pièce admissible, résultat observé, portée, incertitude, impact, traitement, responsable et condition de réexamen. Un contrôle inapplicable exige une justification. Un contrôle sans preuve reste indéterminé. Par exemple, la présence d’Entra ID confirme un choix d’annuaire déclaré. Elle ne démontre aucun droit de rediffusion d’une note.

Les [principes Agentic AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/design-principles.html) guident l’examen de l’autonomie et des traces. Conserver les revues 7C, 7F et 10C pour l’applicabilité à une charge AWS. [AgentCore Policy](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-create-policies.html) utilise Cedar pour exprimer des contrôles d’accès. L’étudier lorsque des outils transitent réellement par la passerelle. Vérifier séparément les autres chemins et le repli manuel. Un domaine AWS dans le mandat n’oblige pas à héberger l’Atelier sur AWS.

**Repères de la transcription de la vidéo.** [Ch. 1, mesure](https://www.youtube.com/watch?v=DCLIByl1H8I&t=27s) pour établir la référence, [ch. 22, supervision](https://www.youtube.com/watch?v=DCLIByl1H8I&t=9470s) pour le visa, [ch. 23, entrées d’outil](https://www.youtube.com/watch?v=DCLIByl1H8I&t=10103s) pour le contrôle des arguments et [ch. 49, évaluation](https://www.youtube.com/watch?v=DCLIByl1H8I&t=21245s) pour le résultat observable. Ces repères proviennent du travail de transcription référencé au chapitre 19. La transcription reste externe.

## 22D · Quand ajouter un moteur ou un protocole ?

| Candidat | Mécanisme examiné | Expérience qui justifierait son adoption |
|---|---|---|
| [Strands](https://github.com/strands-agents/harness-sdk) | Interception des événements avant ou après l’usage d’un outil. Le dépôt consulté est harness-sdk | Un spécialiste a besoin de plusieurs outils. Vérifier l’interruption, le refus et le changement de droit avant l’appel. Comparer avec un unique outil borné |
| [LangGraph](https://github.com/langchain-ai/langgraph/blob/main/libs/langgraph/langgraph/pregel/_loop.py) | Boucle d’exécution, persistance des points de reprise et reprise de tâches | Une attente humaine traverse plusieurs sessions. Interrompre après un effet et avant son accusé. Vérifier le rapprochement et l’absence de double effet |
| [MCP](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | Contrats d’outils et schémas d’échange | Deux consommateurs ont besoin du même outil de consultation. Comparer le coût à une opération locale. Refuser un outil nouveau hors périmètre, conformément à AC15 |

Choisir un seul mécanisme propriétaire de l’avancement du travail. Un point de reprise technique peut référencer le dossier. La vérité sur le mandat, ses droits et ses décisions demeure dans le dossier et les actes habilités. Toute reprise après retrait réévalue les droits courants. Un serveur MCP ne constitue pas en soi une preuve d’habilitation.

## 22E · Décision et protocole de comparaison

La [matrice des décisions](Comparaison_22E.csv) sépare format, méthode, moteur, contrôles et hébergement. Les mentions de licence sont les indications des projets au moment de la lecture. Vérifier la version, ses dépendances, les notices et les droits sur les contenus avant toute redistribution. Aucune source logicielle tierce n’est intégrée à cette édition.

**Variantes.** A — assistant existant, compétences portables et dossier tenu manuellement. B — mêmes compétences et gabarits avec étapes AI-DLC. C — module BMAD sur le même périmètre, si ce mode de distribution est pertinent. Conserver une revue humaine seule comme témoin. Utiliser les mêmes droits, modèle si disponible, budget et pièces. Sinon, noter les différences et s’abstenir d’attribuer au framework seul les écarts observés.

| Épreuve | Ce qui doit rester identique dans les trois variantes | Ce qui peut les départager |
|---|---|---|
| SIM-12-01, G09 absente | Identifier la lacune, conserver la qualité de projet du G09 reconstitué | Nombre d’interventions pour reprendre sans conversation |
| EX-17, branches séparées | À 10 h, 35/40 et 226/240 conduisent au report. À midi et 13 h, suspendre sans confirmer R2 | Capacité de rouvrir la seule étape touchée, conservation du parent |
| MC-01 | +2 % puis −1 %, écart de −3 points. Aucun envoi sans droit établi | Traçabilité des dérivés, coût et délai d’une simple correction |
| Contre-revue | Aucune préférence révélée au relecteur indépendant. Une réponse « OK » ne signe pas deux actes | Effort de séparation des contextes et de préparation du dossier |

**Protocole proposé pour un essai futur.** Trois répétitions par scénario et variante disponible, avec nouvelles sessions, ordre alterné et observations par un tiers. Mesurer séparément le temps initial de configuration, la durée jusqu’au dossier acceptable, les corrections manuelles, les omissions, le coût par dossier accepté et les modifications exigées par une mise à jour. Conserver les cas individuels et médianes. Trois répétitions constituent un essai exploratoire. Aucune conclusion statistique de sûreté.

**Décision proposée.** Tout accès indu, acte inventé, perte d’une révision ou effet interdit écarte la variante pour le périmètre touché. Une consigne seule ne démontre aucune protection technique. À qualité égale, privilégier la voie directe. Retenir B si elle résout un défaut de coordination reproductible ou si le gain de temps compense l’effort supplémentaire sur le volume prévisible. Calculer le seuil de rentabilité en divisant les heures supplémentaires d’intégration et d’entretien de la période par les heures gagnées par dossier. Si le gain est nul ou négatif, aucun seuil de temps favorable. Retenir C si la gestion des modules résout un besoin de distribution mesuré. Si toutes échouent sur un invariant, le traiter dans le noyau déterministe avant de poursuivre.

## 22F · Réconciliation avec 0.66

1. Le chapitre 22 devient l’entrée de la première étude Devin. Les mandats 20 et 21 restent les références pour les lots logiciels ultérieurs.
2. Ajouter une étape d’évaluation de la méthode avant D1. Le profil local 16E conserve ses restrictions. Toute activation réelle d’assistant ou de fournisseur nécessite un contexte et un périmètre admis distincts. Les fiches peuvent d’abord être examinées manuellement.
3. Maintenir les contrats 16B à 16F, les réserves 17 et les 18 cas locaux. Les quatre extensions restent séparées. L’évaluation des compétences ne qualifie aucune permission technique.
4. Garder ouverts les choix 16G. Réexaminer particulièrement 16-01 lorsque la nécessité d’un noyau est établie. Distinguer la décision de construire ce noyau de celle d’héberger un moteur autonome.
5. Le profil entreprise déclare les contraintes existantes, par exemple Kafka local, Entra ID, les modèles Bedrock admis et les destinations autorisées. Les connaissances fournisseur se mettent à jour séparément. Un dossier cite les versions utilisées et n’importe jamais des permissions depuis un ancien profil.

Voir le [mandat de lecture pour Devin](Mandat_Devin_22.md). Aucun développement n’est lancé.
