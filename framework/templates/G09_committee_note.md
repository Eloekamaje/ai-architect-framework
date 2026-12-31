---
template_id: "G09"
template_version: "1.0.0"
method_version: "0.2.0-alpha.2"
mandate_id: "<MANDATE-ID>"
revision_id: "R1"
parent_revision: null
status: "proposed"
human_decision_status: "pending"
blind_review_excluded: true
profile_id: "<synthetic-manual|synthetic-agentic|enterprise-approved>"
information_classification: "<unknown|synthetic_public|synthetic_internal_exercise|...>"
decision_authority_5l: "<L01|L04|L10|L22|L28>"
created_at_iso8601_tz: "<YYYY-MM-DDTHH:MM:SS±HH:MM>"
author: "<architect-or-assistant-draft>"
independent_reviewer_rex: "<to-be-confirmed>"
source_design_ref: "docs/design/conception/7E/Gabarits/G09_Comite.md"
---

# G09 · Note exécutive de comité

> **Statut : `proposed` — Projet d'avis soumis à arbitrage humain explicite (`TR24` / `AC09`).**
> **Exclusion `AC05` :** ce document contient une proposition d'avis et ne doit **jamais** être inclus dans un paquet de contre-revue indépendante (`REX`).

---

## 1. Décision sollicitée (`5L`)

- **Verbe de décision et périmètre exact :** `<ex. autoriser une étude ciblée / retenir l'option déterministe / différer en attente de preuve>`
- **Autorité décisionnelle compétente (`5L`) :** `<acte Lxx et rôle humain habilité>`
- **Plafond financier, durée ou limite explicite :** `<montant + devise + horizon, ou sans objet>`
- **Date d'arbitrage attendue et conséquence d'un report :** `<date ISO-8601 et impact>`

---

## 2. Problème métier et ligne de base sans IA

- **Problème et dommage actuel :** `<résumé factuel issu de G01>`
- **Mesure clé de référence :** `<valeur actuelle, numérateur/dénominateur, population, période, source>`
- **Ligne de base sans IA comparée (`P01`–`P06`) :** `<option de référence conservée comme comparateur obligatoire>`

---

## 3. Comparaison des variantes admissibles et sensibilité (`G08`)

> Montrer **séparément** les échecs mesurés, les erreurs critiques éliminatoires et les **preuves absentes, partielles ou expirées** (`AC04`, `AC20`, `REV-R02`). Ne jamais interpoler une mesure manquante.

| Variante | Options `7A` | Cas courants (`passed/total`) | Exceptions (`passed/total`) | Erreurs critiques | Coût complet (`devise`) | Coût / succès utile | Surcoût marginal vs référence | Statut d'admissibilité (factuel) | Réf. preuve (`EV-xxx`) |
|---|---|---|---|---|---|---|---|---|---|
| `A` *(sans IA)* | `<Pxx>` | `<n/N ou unknown>` | `<n/N ou unknown>` | `<0 ou n>` | `<montant ou unknown>` | `<calcul ou N/A>` | `0` | `<admissible / sous seuil / non mesuré>` | `<EV-xxx>` |
| `B` | `<Pxx>` | `<n/N ou unknown>` | `<n/N ou unknown>` | `<0 ou n>` | `<montant ou unknown>` | `<calcul ou N/A>` | `<delta ou N/A>` | `<admissible / éliminée / non mesurée>` | `<EV-xxx>` |

- **Fait ou seuil qui inverserait le choix (sensibilité) :** `<variation de volume, taux d'exceptions, coût humain ou résultat d'essai manquant>`
- **Écarts de preuves / couverture partielle (`AC04`, `AC20`) :** `<zones non couvertes ou preuves expirées limitant la portée de la conclusion>`

---

## 4. Risques résiduels, objections indépendantes (`REX`) et réversibilité

- **Objection la plus forte issue de la contre-revue neutre (`REX`) :** `<synthèse fidèle de l'avis minoritaire ou de la réserve critique>`
- **Risques critiques / élevés ouverts (`7B`, `RSK-*`) et propriétaires (`5L`) :** `<ID risque RSK-*, contrôle commun requis, propriétaire humain>`
- **Voie de retour et réversibilité :** `<comment revenir à l'existant ou changer de composant/fournisseur sans perte de contrôle>`
- **Réserves explicites (incluant `F10` si référence publique fournisseur non attestée en compte) :** `<limites de validité>`

---

## 5. Arbitrage proposé

- **Option d'arbitrage soumise au comité :** `<Décider avec bornes | Limiter le périmètre | Différer en attente de preuve | Conserver l'existant>`
- **Prochaine preuve exigée, responsable et échéance :** `<preuve exacte, propriétaire, date>`
- **Conditions de réouverture / d'arrêt immédiat :** `<seuils de suspension ou déclencheurs de revue>`
- **Suite documentaire après comité :** consigner la décision signée dans `decisions.jsonl` (et `G04` ADR si décision d'architecture structurante).

---

## 6. Traçabilité des preuves (Modèle à 5 dimensions · `ADR-002`) et enregistrement de la décision humaine

| `evidence_ref` | Affirmation ou réserve appuyée | `availability` | `completeness` (`covered` / `uncovered`) | `temporal_validity` & `[start, end)` TZ | `authorization` | `provenance` |
|---|---|---|---|---|---|---|
| `EV-001` | `<affirmation>` | `absent` | `unknown` (`—` / `—`) | `unknown` (`—`) | `unverified` | `synthetic_exercise` |

### Décision humaine explicite (`TR24` — un « OK » générique ou ambigu est rejeté · `AC09`)
- **Critère de remise (`7E`) :** le président de comité peut formuler le vote, ses limites, le décideur et la prochaine preuve en moins d'une minute.
- **Acte `5L` statué :** `<Lxx>`
- **Statut de décision :** `pending` *(valeurs explicites après vote : `approved` | `approved_with_conditions` | `deferred` | `rejected`)*
- **Décideur humain, horodatage ISO-8601 TZ et conditions exactes :** `<à renseigner exclusivement par l'autorité humaine>`
