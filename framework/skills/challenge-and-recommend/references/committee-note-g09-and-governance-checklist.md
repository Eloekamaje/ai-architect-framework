# Liste de contrôle `G09_committee_note.md` et gouvernance de décision (`SKL-11`, `5L`, `TR24`)

Référence chargée en **Mode B (`G09`)** par [`SKILL.md`](../SKILL.md). S'appuie sur [`adaptive-interaction-policy.md`](../../../../framework/policies/adaptive-interaction-policy.md), [`expert-discovery-policy.md`](../../../../framework/policies/expert-discovery-policy.md), `PB-07`, `PB-13`, `PB-14` et `framework/templates/G09_committee_note.md`.

---

## 1. Préservation de l'avis indépendant `REX` et discipline de recommandation

- **Zéro censure de `REX` :** la section 4 de `G09` reproduit fidèlement l'**objection la plus forte** issue de `REX_counter_review.md` et toute réserve `P0`/`P1`. Si aucune contre-revue `REX` n'a été menée, inscrire explicitement **« Contre-revue indépendante `L03` absente »** et interdire toute recommandation d'engagement ou de pilote.
- **Arbitrage honnête parmi 4 options :**
  1. **`Décider avec bornes`** : uniquement si preuves complètes et valides, seuils atteints, zéro erreur éliminatoire, `REX` intégré, et plafond coût/durée/périmètre explicite.
  2. **`Limiter le périmètre`** : lorsqu'une variante réussit un segment (ex. cas courants) mais échoue ou reste non prouvée sur un autre (`PB-07`), avec routage et exclusions explicites.
  3. **`Différer en attente de preuve`** : obligatoire dès qu'une mesure critique, un droit (`L02`/`L10`), un seuil (`L11`) ou une preuve expirée (`AC20`) manque.
  4. **`Conserver l'existant`** : obligatoire si la ligne de base sans IA (`P01`–`P06`) satisfait le besoin à coût/risque inférieur ou si le surcoût marginal IA n'est pas justifié.
- **Sensibilité obligatoire :** nommer le fait ou seuil chiffré qui **inverserait** la recommandation (volume, taux d'exceptions, temps de relecture `RSK-CO01`, prix de licence).

---

## 2. Séparation stricte des autorités `5L` (`PB-13`, `PB-14`)

Ne jamais fusionner des actes distincts dans une seule validation :
- **`L01`** (commanditaire métier) : périmètre, bénéfice, priorité métier ;
- **`L03`** (contre-revue indépendante `REX`) : second regard neutre sans conflit d'intérêt ;
- **`L02` / `L04`** (propriétaire de données / accès) : droit d'usage des sources et écriture éventuelle ;
- **`L10` / `L15`** (destination / sécurité & conformité) : destination de traitement, classification, incidents ;
- **`L11` / `L17`** (évaluation / finances) : seuils par segment, coût complet ;
- **`L18` / `L22` / `L23`** : qualification de version modèle (`L18`), choix d'architecture (`L22`), dérogation bornée à un standard (`L23`, avec compensation, test et date de sortie) ;
- **`L28` (ouverture de pilote)** : acte **strictement distinct** de la validation de `G09` ; impossible sous profil synthétique (`MVP-0A`) ;
- **`L06` / `L19` / `L27`** : partage d'une leçon expurgée (`PB-14`), jamais automatique.

---

## 3. AWS optionnel (`F10`) et contrôle final avant remise

- **Pack AWS (`providers/aws/`) :** n'appliquer les contrôles Well-Architected / Generative AI Lens / Agentic AI Lens (`GENOPS01`, `GENSEC01`, `GENREL01`, `GENPERF01`, `GENCOST01`, `GENSUS01`, `AGENT*`) **que** si une variante retenue cible AWS. Rappeler la réserve **`F10`** (documentation publique ≠ attestation de compte, résidence ou conformité). Hors AWS, conserver les critères métier/internes (`EAP-01`–`EAP-09`, `7D`).
- **Critère de remise 1 minute (`7E`) :** le président de comité peut énoncer en moins d'une minute : (1) le verbe de décision et ses bornes, (2) le décideur `5L`, (3) l'objection la plus forte (`REX`), (4) la prochaine preuve exigée avec responsable et échéance.
- **Verrou `TR24` / `AC09` :** vérifier que `status: "proposed"`, `human_decision_status: "pending"` et `blind_review_excluded: true` figurent dans l'en-tête YAML de `G09_committee_note.md`, et rejeter explicitement tout « OK » générique ou accord oral ambigu.
