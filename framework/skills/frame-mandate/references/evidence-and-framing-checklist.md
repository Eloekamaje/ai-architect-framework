# Liste de contrôle preuves (5D) et qualité du cadrage `G01` (`frame-mandate`)

À consulter avant de présenter le projet `G01_framing.md` pour confirmation humaine (`SKL-02` + contrôle qualité `MVP-0A`).

---

## 1. Qualification des preuves au modèle à 5 dimensions orthogonales (`ADR-002`)

Pour chaque preuve ou affirmation importante citée dans `G01`, vérifier les 5 dimensions indépendamment :

| Dimension | Valeurs autorisées | Erreur fréquente à éviter |
|---|---|---|
| **`availability`** | `present` \| `absent` \| `source_unavailable` | Confondre « source injoignable » et « preuve inexistante ». |
| **`completeness`** | `complete` \| `partial` \| `unknown` | Omettre `covered_scope` et `uncovered_scope` lorsque `completeness == partial` (`AC04`). |
| **`temporal_validity`** | `valid` \| `expired` \| `not_yet_valid` \| `unbounded` \| `unknown` + `[start, end)` ISO-8601 TZ | Utiliser une date sans fuseau horaire ou inventer `measurement_date` (`REV-R02`). |
| **`authorization`** | `authorized` \| `denied` \| `revoked` \| `unverified` + `redact_existence_for_unauthorized` | Mentionner le titre ou un extrait d'une pièce non autorisée (`AC03`, `AC08`). |
| **`provenance`** | `primary_original` \| `secondary_extract` \| `reconstructed_draft` \| `synthetic_exercise` | Présenter un résumé oral ou un exercice synthétique comme une attestation primaire signée. |

---

## 2. Vérification pré-remise de `G01_framing.md` (auto-contrôle manuel `MVP-0A`)

Avant de soumettre `G01_framing.md` à l'humain, vérifier point par point :

- [ ] **Incident prioritaire :** aucun incident de sécurité ni aucune donnée réelle d'entreprise (en profil synthétique) n'est présente.
- [ ] **Faits vs Hypothèses vs Inconnues :** chaque chiffre, contrainte et déclaration utilisateur est qualifié (provenance et niveau de preuve 5D) ; aucune suggestion n'est convertie en preuve et zéro donnée ou date n'est inventée (`REV-R02`, `REV-R14.1`).
- [ ] **Prévention des biais d'interaction (`REV-R14.1`, `REV-R14.2`, `REV-R17`) :** aucune réponse recommandée ou présélectionnée sur une question factuelle (classification, autorisation, licence, autorité `5L`), aucune absence de réponse traitée comme accord, contradictions utilisateur clarifiées sans arbitrage silencieux, aucune autorité inférée du vocabulaire de l'interlocuteur, et toute proposition de cadrage présentée comme hypothèse contestable (`status: proposed`).
- [ ] **Qualité de découverte et maturité d'achèvement (`REV-R15`–`REV-R18`) :** aucune question `Blocking` occultée, aucune question redondante ou inutile posée, aucun raisonnement interne brut (*chain-of-thought*) exposé, et correspondance exacte entre la maturité de découverte (`Ready for framing` / `Ready for provisional comparison` / `Blocked pending evidence` / `Blocked pending authorization` / `Escalation required`) et les états `G01` / `16C` (`TR01`, `TR02`, `TR12`, `TR23`, `TR24`).
- [ ] **Cohérence sémantique des patterns et espaces de noms (`REV-R09`, `REV-R10`) :** chaque code `P01`–`P18` cité correspond exactement à `framework/catalogs/architecture-patterns/index.yaml`, et toute référence de risque/revue est qualifiée (`RSK-*` vs `REV-*`).
- [ ] **Neutralité technologique :** aucune recommandation prématurée de RAG, d'agent, de fine-tuning, de Bedrock ou d'un fournisseur non justifié par des preuves ; une **ligne de base déterministe sans IA** (`P01`–`P06`) figure explicitement.
- [ ] **Qualification des capacités en 6 dimensions (`REV-R11`) :** chaque capacité critique distingue politique d'entreprise (`enterprise_policy_status`), existence confirmée, disponibilité mandat, autorisation d'usage, adéquation technique et preuve — sans jamais confondre `approved` avec disponible/autorisé.
- [ ] **Segments et erreur critique :** population courante et exceptions graves sont distinguées ; au moins une erreur critique éliminatoire / condition d'arrêt est formulée.
- [ ] **Classification et dérivés :** la sensibilité maximale et l'héritage de classe par les dérivés (prompts, embeddings, index, caches, journaux) sont explicités (`EAP-07`).
- [ ] **Frontière lecture / écriture :** toute écriture dans un système métier est exclue ou explicitement isolée en mandat séparé.
- [ ] **Contradictions et questions décisives ouvertes (`REV-R13`) :** toute contradiction est citée avec son autorité `5L` et bloque la conclusion concernée ; seules les questions réellement non résolues (0 à 3 maximum) figurent — aucune question artificielle inventée sur un mandat complet.
- [ ] **Confirmation humaine :** `status: proposed` et `human_validation_status: pending` sont conservés ; le message de remise demande une **confirmation explicite** à l'autorité humaine (`L01` / `L22`).
