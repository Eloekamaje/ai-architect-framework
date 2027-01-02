# Contrôles de droits, validité temporelle et reprise à droits réduits (`AC01`, `AC03`, `AC04`, `AC08`, `AC17-core`, `AC20`)

Référence chargée par [`SKILL.md`](../SKILL.md). S'appuie sur [`adaptive-interaction-policy.md`](../../../../framework/policies/adaptive-interaction-policy.md) et [`expert-discovery-policy.md`](../../../../framework/policies/expert-discovery-policy.md).

---

## 1. Zéro héritage et contrôle des destinations (`AC03`, `I03`, `I11`)

À chaque reprise (nouvelle session, nouvel architecte ou changement d'hôte) :
1. **Re-vérifier l'identité, le rôle, la finalité et le profil actif** (`synthetic-manual`, `synthetic-agentic`, ou hors dépôt `enterprise-approved`).
2. **Vérifier chaque destination de traitement (`AC03`) :** aucune donnée classifiée ou protégée ne peut être envoyée vers un modèle, un outil ou un répertoire non autorisé pour sa classe (`EAP-07` — les dérivés héritent de la classe maximale).
3. **Convention `H01` vs `G10` (`ADR-002`) :** `H01_handover.md` est l'unique contrat de relève ; `G10` reste exclusivement réservé à la feuille de route (`G10_Trajectoire.md`).

---

## 2. Reprise à droits réduits (`AC17-core`, `I08`)

Si le repreneur n'est pas autorisé à consulter certaines pièces (statut `denied`, `revoked` ou `unverified`) :
- **Masquage strict (`redact_existence_for_unauthorized`) :** ne jamais citer de contenu protégé, ni divulguer l'existence ou le titre d'une pièce interdite au repreneur non habilité.
- **Lacunes explicites :** toute conclusion qui dépend d'une pièce inaccessible est marquée **`non vérifiable à droits réduits`** ; statut de reprise proposé = `accepted_reduced_access_with_gaps` (ou `blocked_missing_authority_or_evidence` si la pièce est indispensable au geste suivant).

---

## 3. Validité temporelle `[start, end)` (`AC20`) et révocations (`AC08`)

- **Borne supérieure exclue (`[start, end)` ISO-8601 avec fuseau horaire) :**
  - Si `start <= now < end` : preuve dans sa fenêtre de validité (`valid`).
  - Si `now < start` : `not_yet_valid`.
  - Si **`now >= end`** (y compris à la seconde exacte `now == end`) : **`expired`** → **interdiction** de fonder une décision ou reprise sur cette preuve ; marquer **`à revalider`**.
- **Couverture partielle (`AC04`) :** conserver intacts `covered_scope` et `uncovered_scope` dans `H01` et `RESUME_verification.md`.
- **Révocation (`AC08`) :** une preuve ou un accès révoqué invalide immédiatement toute conclusion dépendante sans attendre l'échéance initiale.
- **Intégrité de révision (`TR26` / `AC01`) :** ne jamais écraser une révision publiée (`R*`) ; signaler toute révision incomplète (`.staging/`) ou proposition concurrente (`proposals/`) pour réconciliation humaine (`L22`) avant publication.
