# Fiche récapitulative intermédiaire d'atelier (`frame-mandate`)

*Ressource légère utilisée entre deux tours de conversation pour restituer la valeur progressive (`REV-R18`), rendre visibles les acquis, les implications architecturales, les hypothèses, les inconnues, l'état de maturité de découverte (`REV-R15`), une éventuelle proposition de cadrage (`REV-R14.2`) et les prochaines questions priorisées qualitativement (`REV-R14.1`, `REV-R16`, `REV-R17`) avant de générer `framework/templates/G01_framing.md`. N'afficher que les rubriques utiles au tour courant (zéro répétition mécanique).*

> **Note de registre :** face à un interlocuteur métier, formuler les points ci-dessous en **langage métier clair** (sans exposer les codes internes du framework tels que `REV-R14`, `RSK-*`, `EAP-*` ou `L01`–`L28`). Conserver la traçabilité complète des identifiants dans le livrable d'architecture `G01_framing.md`.

```markdown
## Synthèse intermédiaire de cadrage (Statut : en cours — hypothèse à confirmer)

- **Ce que nous avons compris & implications qui émergent :** <1–3 phrases factuelles : besoin métier + effet architectural clé>
- **Déjà établi (déclarations et contexte connu) :**
  - <point 1 — source et niveau de confirmation>
- **Hypothèses de travail (à confirmer ou contester) :**
  - <hypothèse 1 — impact si elle change>
- **Risques ou angles morts à surveiller dès maintenant :**
  - <risque contextualisé en langage clair>
- **Inconnues conservées explicitement (et interlocuteur compétent si différé) :**
  - <inconnue 1>
- **Patrimoine technique examiné :** <existant confirmé, disponibilité projet, autorisation d'usage et preuves à confirmer>
- **Ligne de base sans IA envisagée :** <ex. simplification du parcours / règles déterministes / recherche fédérée filtrée>
- **Contradictions ou alertes classification / droits :** <aucune ou point exact + décideur concerné>
- **Maturité du cadrage :** <Prêt pour validation du cadrage | Prêt pour comparaison provisoire après accord | Bloqué en attente de preuve | Bloqué en attente d'autorisation | Escalade requise>

### Proposition de cadrage à valider (optionnel — uniquement si justifiable)
- **Constat :** <synthèse factuelle>
- **Options envisageables :** <Option 1 sans IA / Option 2 / ...>
- **Proposition privilégiée (hypothèse de cadrage, non approuvée) :** <piste + avantages, limites, risques et conséquences>
- **Validation demandée :** `A.` Confirmer · `B.` Partiellement adaptée · `C.` Contester / proposer d'autres alternatives · `D.` Reporter

### Prochaines questions priorisées (`0` à `3` max — `1` seule si complexe ; uniquement bloquantes ou à forte valeur décisionnelle)
*(Si le dossier est déjà suffisamment documenté et cohérent, passer directement à la synthèse complète `G01_framing.md` avec `0` question ouverte.)*

**Q1 — <Question ciblée unique>**
- *Pourquoi cela compte :* <raison décisionnelle concise en 1 phrase>
- *Conséquence sur le mandat :* <impact concret sur l'architecture, le périmètre ou les risques>
- *Sélection (unique ou multiple, notation courte ex. `C et D` acceptée) :*
  - `A.` <option experte contextualisée 1 — brève implication si utile>
  - `B.` <option experte contextualisée 2 — brève implication si utile>
  - `C.` <option experte contextualisée 3 — brève implication si utile>
  - `D.` Information inconnue, à investiguer
  - `E.` Reporter à plus tard / Autre réponse libre
```
