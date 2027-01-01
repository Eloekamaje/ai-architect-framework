# Politiques transverses d'interaction et de comportement (`framework/policies/`)

Ce répertoire héberge les **politiques méthodologiques transverses** de l'Atelier Architecte IA (Ensemble 1, `ADR-003`), réutilisables sans duplication par l'ensemble des compétences Agent Skills (`frame-mandate`, `compare-options`, `challenge-and-recommend`, `handover-and-resume`) ainsi qu'en mode manuel (`synthetic-manual`).

## Pourquoi un répertoire `framework/policies/` dédié ?

- **Zéro duplication :** évite de copier les règles d'interaction guidée et de posture de conseil dans chaque répertoire `framework/skills/<name>/references/`.
- **Séparation claire avec `framework/catalogs/` :** `framework/catalogs/` contient le savoir d'architecture structuré en YAML (`7A`, `7B`, `7D`, `5L`, `7F`, `EAP-01`–`EAP-09`), tandis que `framework/policies/` porte les contrats comportementaux transverses indépendants des hôtes.
- **Accessibilité cohérente et source canonique unique (`REV-R12.1`, `REV-R14.3`) :** `framework/policies/` est explicitement inscrit en liste blanche et projeté en lecture seule à la racine de l'espace isolé (`framework/policies/`, à la même profondeur canonique que dans le dépôt) par le lanceur d'évaluation isolée — sans duplication, sans lien symbolique, et sans jamais exposer `evals/` ni `docs/`. Les liens relatifs depuis `SKILL.md` (`../../../framework/policies/...`) et depuis les références imbriquées (`../../../../framework/policies/...`) résolvent ainsi vers la même source canonique dans le dépôt, en mode manuel isolé et en mode agentique isolé (`.claude/skills/<skill>/`).
- **Sobriété `MVP-0A` (Couche C1) :** ces documents définissent une référence comportementale et un contrat logique portable, sans moteur d'exécution propriétaire ni schéma physique prématuré.

## Inventaire

| Politique | Référence | Portée | Compétences consommatrices |
|---|---|---|---|
| [`adaptive-interaction-policy.md`](./adaptive-interaction-policy.md) | `REV-R14.1`, `REV-R14.2`, `REV-R14.3` | Questionnement guidé adaptatif, posture d'architecte conseil, prévention des biais (factuel vs conseil), séparation langage métier / traçabilité technique, contrat d'interaction portable (15 attributs) et dégradation progressive multi-hôtes. | `frame-mandate` (actif), puis `compare-options`, `challenge-and-recommend`, `handover-and-resume` |
| [`expert-discovery-policy.md`](./expert-discovery-policy.md) | `REV-R15`, `REV-R16`, `REV-R17`, `REV-R18` | Découverte pilotée par les décisions et réduction d'incertitude (`REV-R15`), priorisation qualitative des questions (`REV-R16`), génération experte d'options contextualisées (`REV-R17`), interaction progressive (`REV-R18`), adaptation `Guided` / `Collaborative` / `Expert`, 16 dimensions dynamiques et critères d'achèvement mappés sur `TR01`–`TR26` / `G01`. | `frame-mandate` (actif), puis `compare-options` (dans le strict respect d'`AC05`), `challenge-and-recommend`, `handover-and-resume` |
