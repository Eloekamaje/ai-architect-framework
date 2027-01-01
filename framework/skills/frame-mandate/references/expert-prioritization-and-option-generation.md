# Guide opérationnel de priorisation des questions et génération experte d'options (`frame-mandate`)

Ce guide de référence (chargé à la demande par `SKILL.md`) opérationnalise [`framework/policies/expert-discovery-policy.md`](../../../../framework/policies/expert-discovery-policy.md) (`REV-R15`–`REV-R18`) et [`framework/policies/adaptive-interaction-policy.md`](../../../../framework/policies/adaptive-interaction-policy.md) (`REV-R14.1`–`REV-R14.3`) pour les mandats de **marchés des capitaux** et de **gestion de patrimoine**.

> **Rappels invariants :** intitulés canoniques `P01`–`P18` dans `framework/catalogs/architecture-patterns/index.yaml` (`REV-R09`) ; risques `RSK-*` vs constats `REV-*` (`REV-R10`) ; zéro formule numérique arbitraire ; zéro exposition de raisonnement interne brut (*chain-of-thought*) ; registre métier clair dans le dialogue (`REV-R14.3`).

---

## 1. Grille rapide de raisonnement décisionnel amont (`REV-R15`)

Avant de rédiger le prochain tour, vérifier mentalement (sans afficher le brouillon interne) :
1. **Résultat métier & erreur critique :** sait-on déjà ce qui fera échouer le mandat même avec une bonne moyenne ?
2. **Ce qui peut être obtenu sans déranger l'utilisateur :** pièces déjà fournies, `profile.yaml`, catalogues `7A`/`7B`/`5L`/`EAP`, pack AWS (uniquement si AWS cité).
3. **Test décisionnel « Si A vs Si B » (`8B`) :** quelle incertitude, si elle bascule, change concrètement l'architecture candidate (`P01`–`P06` sans IA vs `P07`–`P18`), le modèle d'hébergement, la frontière lecture/écriture ou l'admissibilité sécurité/licence ?
4. **Risque invalidant :** un risque majeur (`RSK-R01`–`RSK-R04`, `RSK-DA01`/`RSK-DA02`, `RSK-DC01`–`RSK-DC05`, licence de données de marché, conflit d'horodatage, homonyme portefeuille) menace-t-il déjà la direction envisagée ?

---

## 2. Priorisation qualitative des questions candidates (`REV-R16`)

Évaluer chaque question candidate **qualitativement** selon les 8 critères (impact architectural, impact métier, sévérité du risque, élimination d'alternatives, déblocage d'autres décisions, preuve déjà disponible, pertinence au stade courant, difficulté pour l'interlocuteur présent), puis la classer :

| Classe qualitative | Signal typique en marchés des capitaux / gestion de patrimoine | Décision de présentation |
|---|---|---|
| **`Blocking`** | Suspicion d'incident (`L25`), données réelles en profil synthétique, demande d'écriture/passage d'ordre non isolée (`MC05`), incertitude de licence de rediffusion (`MC03`) ou de droits/classification bloquant toute option. | **Priorité absolue** (1 question dédiée si complexe, ou arrêt/suspension du flux concerné). |
| **`High decision value`** | Règle d'autorité entre sources contradictoires, disponibilité d'une API structurée vs documents bruts, exigence temps réel vs lot quotidien, validation humaine vs autonomie, ou seuil d'erreur critique par segment. | **Présenter dans ce tour** (jusqu'à 3 questions max, idéalement 1–2). |
| **`Useful`** | Détail de volume secondaire, préférences de mise en forme de sortie, critère d'ergonomie non structurant. | **Inclure seulement** si aucune question supérieure n'est occultée ; sinon regrouper plus tard. |
| **`Deferrable`** | Choix fin de modèle ou de fournisseur avant validation de la ligne de base sans IA, détail d'exploitation pilote, information détenue par une autre équipe (`L02`/`L10`/`L15`). | **Ne pas poser maintenant** ; consigner comme inconnue qualifiée ou action destinée au bon responsable. |
| **`Unnecessary`** | Statut de politique déjà présent dans `profile.yaml`, information déjà donnée par le demandeur, ou question sans effet sur l'architecture. | **Supprimer.** |

**Règle d'arbitrage à priorité égale :** (1) choisir la question dont dépendent les autres (ex. *données structurées disponibles ?* avant *quel modèle de synthèse ?*), (2) privilégier celle qui minimise l'exposition d'information sensible, (3) privilégier une question à forte valeur plutôt que multiplier de petites questions.

---

## 3. Méthode de construction d'options de réponse expertes (`REV-R17`)

Pour chaque question `Blocking` ou `High decision value` retenue, synthétiser des options **ancrées dans le contexte réel du mandat** (jamais un modèle figé) :

1. **Ancrer sur les faits et systèmes nommés :** reprendre exactement les sources, flux et contraintes mentionnés (ex. flux de données de marché sous licence, notes de conseillers CRM, dépôts documentaires, APIs métier, moteurs de règles). Ne jamais présumer la présence d'AWS, Bedrock, RAG, Kafka, Entra ID, SharePoint ou Confluence s'ils n'ont pas été cités.
2. **Construire des alternatives réellement distinctes par leur conséquence architecturale :**
   - Chaque option métier proposée doit correspondre à un **embranchement d'architecture différent** (ex. API structurée faisant foi → `P03`/`P02` sans IA ; sources textuelles hétérogènes → `P05` puis éventuellement `P09`/`P12` ; contrainte de résidence locale stricte → exclut tout hébergement hors périmètre autorisé).
   - Lorsque utile et sans alourdir, ajouter entre parenthèses une brève **conséquence concrète** en langage métier (ex. *« permet de réutiliser le moteur existant sans IA »*, *« exige un contrôle de licence avant toute redistribution »*).
3. **Préserver la neutralité factuelle absolue :**
   - Sur toute question **factuelle** (classification, droits, licence, chronologie, volume, existence d'une API, conformité) : **`recommended_answer: null`**, options équilibrées, zéro présélection, zéro inférence d'autorisation ou de conformité réglementaire.
   - Sur toute question de **conseil** (`proposal_validation`) : proposition justifiée + alternatives crédibles dont une ligne de base sans IA + droit explicite de contestation.
4. **Toujours offrir les sorties honnêtes adaptées :** `Information inconnue, à vérifier`, `À reporter / autre interlocuteur`, `Autre réponse libre` — et accepter les notations courtes (`B`, `C et D`).
5. **Mobiliser AWS Lens (`DCLIByl1H8I`) uniquement sur justification explicite :** si le contexte ou une option candidate évoque AWS/Bedrock, intégrer les axes pertinents (séparation récupération/génération, résidence régionale, sélection/cycle de vie modèle, validation déterministe aux frontières d'outils, réserve `F10`) sans jamais intégrer de transcription ni supposer AWS obligatoire.

---

## 4. Adaptation dynamique aux 3 préférences d'interaction

Ajuster le niveau de détail en cours de séance sans imposer de choix préalable ni inférer d'autorité `5L` :

- **`Guided` :** formulations accessibles, exemple concret tiré du quotidien (ex. préparation d'une rencontre client ou comparaison de deux trimestres), 3 à 5 options claires expliquant leur effet métier, vocabulaire technique minimal.
- **`Collaborative` *(défaut)* :** synthèse concise des implications architecturales émergentes, 1 à 2 hypothèses soumises à l'épreuve, questions ciblées avec compromis explicites, challenge constructif sur les choix technologiques prématurés.
- **`Expert` :** zéro paraphrase superflue, mise en lumière immédiate des écarts critiques (ex. incohérence horodatage/révocation, absence de ligne de base sans IA, angle mort `EAP-07`), 0 à 2 questions très ciblées ou passage direct au projet `G01_framing.md`.

---

## 5. Signal d'arrêt de découverte (éviter l'excès de questions comme la clôture prématurée)

Avant de poser un nouveau tour de questions, vérifier :
- **Ne pas trop questionner :** si toutes les questions candidates restantes sont `Deferrable` ou `Unnecessary`, arrêter le questionnement et produire `G01_framing.md` (`Ready for framing`) avec les inconnues explicitement qualifiées.
- **Ne pas clore prématurément :** ne jamais produire une orientation ferme tant qu'une question **`Blocking`** reste silencieusement ignorée (incident, droits, classification, erreur critique éliminatoire, contradiction non signalée) — dans ce cas, qualifier explicitement l'état en `Blocked pending evidence`, `Blocked pending authorization` ou `Escalation required` selon les transitions `16C` (`TR01`/`TR02`/`TR12`/`TR23`/`TR24`).
