# ADR-006 · Frontière stricte entre raisonnement assisté et validation déterministe

- **Statut :** `Proposed`
- **Date :** 31 décembre 2026
- **Traçabilité conception v0.68 :** Opérationnalise `16B`–`16D`, `19A`, `21B`, `21D`, `22B`, `23C` ; traite `INC-02` et `INC-09`
- **Autorité requise :** Décideur d'architecture (`L22`) et Sécurité (`L07`)

---

## Contexte

Les modèles de langage (LLM) excellent dans la formulation, la synthèse, la génération d'hypothèses alternatives, l'identification d'objections rédactionnelles et l'accompagnement de l'architecte. En revanche, ils sont intrinsèquement **probabilistes et faillibles** sur :
- l'arithmétique exacte et les seuils éliminatoires (`35/40 = 87,5 % < 90 %`) ;
- la comparaison stricte d'intervalles temporels avec fuseaux horaires (`12:00:00-05:00` exclu de `[09:30, 12:00)`) ;
- la concurrence optimiste (`TR26`) et la préservation atomique d'une révision parente (`AC01`) ;
- l'application infaillible d'interdictions de destination, de révocation ou de neutralité de contre-revue (`AC03`, `AC05`, `AC08`), a fortiori face à une injection de prompt indirecte dans un document du dossier (`MC05`, `21D`).

## Décision

Établir une **frontière infranchissable** entre trois catégories de responsabilités :

| Responsabilité | Exécutant autorisé | Règle d'architecture |
|---|---|---|
| **1. Invariants critiques, calculs, validité, transitions d'état et contrôle de forme des droits** | **Noyau déterministe (`src/architect_kernel/`)** — code pur, 100 % testé en TDD, zéro LLM | Toute opération qui calcule un score/coût `G08`, vérifie une date de validité `[start, end)`, vérifie une destination autorisée contre le profil, contrôle la neutralité d'un paquet `REX`, publie une révision `TR26` ou enregistre une trace `I10` **doit** passer par le noyau déterministe. |
| **2. Exploration, structuration, comparaison qualitative, génération de contre-arguments et rédaction de projets** | **Assistant IA (Claude Code / Copilot CLI) guidé par Agent Skills** — ou humain en mode manuel | Un LLM produit exclusivement des **propositions et projets (`status: proposed` / `draft`)** citant des identifiants de preuves vérifiables. Une sortie LLM ne peut jamais modifier directement le statut d'une décision en `approved` ni court-circuiter une garde déterministe. |
| **3. Arbitrages métier, acceptation de risques, dérogations, ouverture de données et signatures (`L01`–`L28`)** | **Autorité humaine nommée** | Seul un acte daté, attribué à une autorité habilitée pour une portée et une révision exactes, fait foi (`AC09` : un « OK » générique ou une phrase dans une pièce n'est jamais une signature). |

### Mapping des invariants déterministes par phase

- **Phase 1 (Incrément 1 / MVP-0 — obligatoire) :**
  - Validation schématique complète (`mandate.yaml`, `revisions.yaml`, `evidence.csv`, `decisions.yaml`, `profile.yaml`) ;
  - Recalcul exact `G08` en `Decimal` (seuils par segment, erreurs éliminatoires, surcoût marginal par succès net, détection dénominateur nul `M7D-22`) → **`AC13`**, **`E07`**, **`E08`** ;
  - Contrôle temporel strict timezone-aware `[start, end)` sur chaque preuve et attestation → **`AC20`**, **`E04`** ;
  - Publication atomique `TR26` par Compare-And-Swap (`expected_parent_revision`, `expected_state_version`) avec isolement des conflits → **`AC01`** ;
  - Contrôle de neutralité du paquet `REX` (détection de termes de préférence/classement/résumé dans titres et métadonnées, vérification d'isolement de répertoire) → **`AC05`**, **`E09`** ;
  - Garde de remise/destination/révocation (`profile.yaml` + `evidence.csv`), refus explicite sans fuite de contenu protégé, rejet des approbations ambiguës et contrôle de disponibilité de trace `I10` → **`AC03`**, **`AC04`**, **`AC08`**, **`AC09`**, **`AC10`**.
- **Phase 2 (Incrément 2 — coordination avancée) :**
  - Machine à états complète des lots, tentatives et réservations (`TR07`–`TR22`) ;
  - Comptabilité de capacité (`AC02`, `AC14`, `AC21`), déduplication de retours (`AC07`), relève à droits réduits (`AC11`), extension de source hors périmètre (`AC19`), retrait de leçon (`AC12`), retrait simulé de modèle (`AC06`) et chronologie d'exposition tardive (`AC22`).

## Alternatives envisagées

| Alternative | Avantages | Inconvénients | Motif de rejet |
|---|---|---|---|
| **Confier les vérifications aux instructions `SKILL.md` (LLM seul)** | Aucun code à maintenir. | Non reproductible, vulnérable aux hallucinations numériques et à l'injection de prompt indirecte, impossible à certifier en CI. | Contraire au principe *« Deterministic validation of critical rules »*. |
| **Utiliser un second LLM « juge » pour valider les invariants** | Peut repérer certaines anomalies rédactionnelles. | Reste stochastique, coûteux, lent et incapable d'offrir une garantie mathématique sur les dates, droits ou concurrence. | Réservé uniquement aux évaluations qualitatives EDD (avec arbitrage humain `19C`), jamais pour les invariants critiques. |

## Conséquences

### Positives
- Les règles critiques deviennent **testables de façon reproductible en millisecondes** en CI, indépendamment de la version du LLM ou de l'hôte (Claude Code vs Copilot CLI).
- Immunise les calculs, la concurrence et les contrôles temporels contre les dérives de modèles et les injections de prompt.

### Négatives et mitigations
- *Le contrôle de neutralité `AC05` comporte une dimension sémantique en plus de la détection lexicale :* combinaison assumée — le CLI bloque mécaniquement les fuites évidentes (fichiers exclus présents, titres contenant un classement ou une recommandation), puis le relecteur humain confirme l'indépendance (`L03`).

## Conditions de réexamen et réversibilité

- **Réexaminer** si de nouveaux types d'invariants déterministes apparaissent lors des mandats pilotes (ex. détection automatisée de PII/secrets avant export).
- **Réversibilité :** les règles déterministes sont encapsulées en fonctions pures indépendantes de la CLI et peuvent être réexposées demain derrière un serveur MCP, une API interne ou un hook CI.
