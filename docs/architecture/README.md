# Mission 001 — Architecture d'implémentation et feuille de route (Bootstrap)

**Date :** 31 décembre 2026  
**Base de conception évaluée :** `docs/design/conception/` — édition **v0.68** (préservée intégralement sans modification)  
**Statut :** Proposition d'architecture documentaire — en attente de revue architecturale avant toute implémentation exécutable  
**Portée :** Évaluation indépendante de la conception v0.68, sélection technologique vérifiée sur sources officielles, ADR, stratégies d'ingénierie et feuille de route incrémentale.

---

## Synthèse exécutive et recommandation principale

La conception `v0.68` de l'**Atelier Architecte IA** présente une maturité conceptuelle, méthodologique et de gouvernance remarquable. Son invariant fondamental — *permettre à un second architecte de reprendre, vérifier et contester une recommandation d'architecture à partir d'un dossier versionné seul, sans historique conversationnel ni dépendance à l'outil du premier* — est solide, pertinent et différenciant.

Cependant, une analyse indépendante met en évidence une **tension structurelle majeure** entre deux visions accumulées au fil des itérations :

1. **Les chapitres 16, 20 et 21** spécifient une *application logicielle locale modulaire* dotée de 19 objets de domaine, 26 transitions d'état (`TR01`–`TR26`), 12 contrats d'interface (`I01`–`I12`), d'un moteur de réservation budgétaire en minutes-personnes et de 18 cas d'acceptation locaux.
2. **Les chapitres 22 et 23** proposent un pivot vers un *kit léger de compétences portables au format Agent Skills (`SKILL.md`)* accompagné d'un dossier de mandat lisible directement (Option A), sans moteur d'orchestration initial.

Or, l'Option A « pure » (fichiers Markdown + prompts seuls) **ne peut pas garantir de façon déterministe** les invariants critiques identifiés par le design (calculs par segment, validité temporelle d'une attestation, concurrence optimiste `TR26`, neutralité de la contre-revue `AC05`, blocage effectif des destinations non admises `AC03`). Inversement, construire d'emblée l'application complète des chapitres 16–21 introduirait une sur-ingénierie prématurée avant même de valider la valeur d'usage auprès des architectes.

### Recommandation : le plus petit incrément fonctionnel de bout en bout (**Increment 1 / MVP-0**)

Nous recommandons une architecture **« Portable Skills + Versioned Workspace + Thin Deterministic Kernel »** (Option A+ enrichie d'un noyau CLI stateless minimal) :

- **Couche 1 — Méthode portable (Agent Skills stricts)** : 4 compétences cœur conformes à la spécification `agentskills.io` (`frame-mandate`, `compare-options`, `challenge-and-recommend`, `handover-and-resume`) adossées aux gabarits `G01`, `G08`, `G09` et au nouveau contrat explicite de relève `H01` (résolvant la collision avec `G10_Trajectoire.md`), stockées dans un répertoire neutre (`framework/skills/`).
- **Couche 2 — Espace de travail de mandat versionné par Git (`mandate-workspace`)** : représentation texte structurée (YAML/JSON/CSV/Markdown) sérialisant les faits, les preuves datées, les révisions immuables (`R1`, `R2`, …), les réserves et les actes de décision humains, sans dépendance à l'historique d'un assistant.
- **Couche 3 — Noyau de validation déterministe mince (CLI stateless, zéro serveur, zéro LLM)** : commandes locales vérifiables et testées en TDD pour les seuls invariants critiques du premier parcours : validation de schémas, recalcul déterministe `G08` par segment (`AC13`), vérification des fenêtres temporelles `[start, end)` (`AC20`), publication atomique de révision `TR26` avec détection de conflit (`AC01`), contrôle de neutralité avant contre-revue (`AC05`), et garde-fous de remise/destination/absence de signature implicite (`AC03`, `AC04`, `AC08`, `AC09`, `AC10`).
- **Couche 4 — Adaptateurs hôtes minces et réversibles** : exposition sans logique métier vers **Claude Code** (cible 1) et **GitHub Copilot CLI** (cible 2), garantissant un fonctionnement intégral en mode manuel local sans aucun modèle.

**Ce qui est volontairement différé après l'Incrément 1 :** le grand livre transactionnel de réservation de capacité en minutes (`AC02`, `AC14`, `AC21`), l'orchestration multi-agents autonome (`AC19`), l'intégration optionnelle **AWS AI-DLC**, le packaging **BMAD**, les serveurs **MCP**, les moteurs **Strands / LangGraph**, ainsi que toute connexion **AWS Bedrock / AgentCore** ou SI d'entreprise.

---

## Cartographie des 12 livrables

| # | Livrable demandé | Document produit | Synthèse du contenu |
|---:|---|---|---|
| 1 | Architecture assessment | [`01-architecture-assessment.md`](01-architecture-assessment.md) | Évaluation indépendante de la v0.68, forces, remise en cause des hypothèses, complexité inutile, opportunités de réutilisation et définition du plus petit incrément de bout en bout. |
| 2 | Design inconsistencies and remaining gaps | [`02-design-inconsistencies-and-gaps.md`](02-design-inconsistencies-and-gaps.md) | Inventaire sourcé des incohérences (collisions `S*` et `G10`, schisme Ch.16-21 vs Ch.22-23, dérive `16E`, écarts `F01`–`F10`, décisions `16G`, lacunes schématiques et sécuritaires). |
| 3 | Proposed repository structure | [`03-repository-structure.md`](03-repository-structure.md) | Arborescence cible complète séparant méthode, fournisseurs, profils, adaptateurs, noyau déterministe, tests/évaluations et exemples synthétiques. |
| 4 | Technology selection and alternatives | [`04-technology-selection-and-alternatives.md`](04-technology-selection-and-alternatives.md) | Évaluation vérifiée des 8 frameworks (versions, licences, maturité, décisions Adopter / Étendre / Construire / Différer) et sélection de la pile minimale. |
| 5 | Architecture Decision Records | [`adr/README.md`](adr/README.md) (`ADR-001` à `ADR-007`) | 7 ADR structurés au statut `Proposed`, réconciliant `16-01` à `16-04` et cadrant le noyau déterministe, le workspace, les adaptateurs et la réutilisation. |
| 6 | Agent and skill implementation strategy | [`06-agent-and-skill-implementation-strategy.md`](06-agent-and-skill-implementation-strategy.md) | Stratégie de mise en œuvre des compétences `SKILL.md`, cartographie `S01`–`S12` et 11 profils, portabilité Claude Code / Copilot CLI et isolation `REX`. |
| 7 | Context management strategy | [`07-context-management-strategy.md`](07-context-management-strategy.md) | Divulgation progressive en 3 paliers, budgets de contexte, cloisonnement des 4 périmètres, prévention des fuites d'hôte et protocole de relève sans conversation. |
| 8 | Testing and agent evaluation strategy | [`08-testing-and-agent-evaluation-strategy.md`](08-testing-and-agent-evaluation-strategy.md) | Pyramide TDD + EDD à 4 niveaux, traçabilité complète `AC01`–`AC22`, `E01`–`E14` et `M7D-01`–`M7D-24`, métriques `pass@k`/`pass^k` et protocole humain à l'aveugle. |
| 9 | Security and governance strategy | [`09-security-and-governance-strategy.md`](09-security-and-governance-strategy.md) | Modèle de menaces agentique, limites réelles d'`allowed-tools`, sécurité et vie privée dès la conception, chaîne d'approvisionnement, traçabilité `K01`–`K20` / `L01`–`L28` et repères BSIF. |
| 10 | Incremental implementation roadmap | [`10-incremental-implementation-roadmap.md`](10-incremental-implementation-roadmap.md) | Trajectoire phasée (Phase 0 à Phase 4), critères d'entrée/sortie, portes de décision humaine (`L22`, `L27`) et clauses de réversibilité. |
| 11 | Initial implementation backlog | [`11-initial-implementation-backlog.md`](11-initial-implementation-backlog.md) | Backlog détaillé des épics et tâches pour l'Incrément 1 (et amorce Incrément 2), avec traçabilité explicite vers les exigences v0.68 et critères d'acceptation. |
| 12 | Proposed AGENTS.md | [`12-proposed-agents-md.md`](12-proposed-agents-md.md) | Spécification et contenu complet prêt à adopter pour le futur `/AGENTS.md` racine après validation architecturale. |

---

## Respect des contraintes de la Mission 001

- **Préservation intégrale de la conception originale :** aucun fichier sous `docs/design/conception/` n'a été modifié, déplacé ou supprimé.
- **Documentation uniquement :** aucun code exécutable, aucune dépendance logicielle, aucun connecteur SI, aucune ressource cloud et aucun déploiement externe n'ont été introduits.
- **Données exclusivement synthétiques :** tous les exemples cités (`SIM-12-01`, `EX-17`, `MC-01`, `GP-01`) proviennent des exercices synthétiques du dossier v0.68.
- **Point d'arrêt respecté :** cette pull request documentaire s'arrête à l'architecture d'implémentation et à la feuille de route en attente de revue et d'arbitrage humain (`L22` / `16G`).
