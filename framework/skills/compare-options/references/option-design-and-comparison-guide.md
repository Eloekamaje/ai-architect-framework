# Guide de conception et de comparaison d'options d'architecture (`compare-options`)

Ce guide opérationnalise `PB-03` (*Comparer les technologies*), `PB-06` (*Décider à partir d'un essai*), `7D` (*Méthode de comparaison*), `SKL-05`/`SKL-07`/`SKL-08` ainsi que les politiques communes [`framework/policies/adaptive-interaction-policy.md`](../../../../framework/policies/adaptive-interaction-policy.md) et [`framework/policies/expert-discovery-policy.md`](../../../../framework/policies/expert-discovery-policy.md) (dans la limite stricte de neutralité `AC05`) pour un architecte de solutions IA d'entreprise.

> **Rappels invariants :** intitulés canoniques de `P01`–`P18` selon `framework/catalogs/architecture-patterns/index.yaml` (`REV-R09`) ; risques préfixés `RSK-` et constats de revue `REV-` (`REV-R10`) ; qualification du patrimoine en **6 dimensions (`REV-R11`)** ; zéro valeur inventée (`REV-R02`) ; zéro recommandation finale dans `G08` (`AC05`).

---

## 1. Construire un éventail d'options sobre, crédible et distinct

Ne jamais imposer un nombre fixe d'options (pas de « 3 options obligatoires » artificielles) ni présumer qu'une option IA est nécessaire :

1. **Toujours commencer par la ligne de base sans IA (`P01`–`P06`) :**
   - `P01` (*Maintien ou simplification du parcours*) : éliminer doubles saisies, validations redondantes ou défauts de processus avant tout outil.
   - `P02` (*Règles déterministes versionnées*) : moteur de règles auditable pour conditions formalisables par le métier.
   - `P03` (*Lecture directe de la source métier*) : état courant faisant foi (habilitations, statuts, soldes).
   - `P04` (*Projection événementielle ou synchronisation planifiée*) : découplage via Kafka / bus existant lorsque le délai de propagation est borné et tolérable (jamais seul pour l'autorisation courante).
   - `P05` (*Recherche lexicale avec filtres*) : réutilisation/assainissement d'un moteur existant (hygiène de versions, métadonnées, glossaire métier).
   - `P06` (*Processus orchestré à étapes fixes*) : enchaînement déterministe sur APIs métier existantes (`EAP-06`).
2. **N'ajouter une famille IA ou hybride que si un écart métier précis le justifie :**
   - **ML prédictif (`P07`–`P08`) :** catégorisation ou score de risque avec abstention à partir d'exemples étiquetés fiables (éprouver avant tout LLM).
   - **Recherche hybride sans génération (`P09`) :** lorsque synonymes et paraphrases font échouer `P05` mesuré, sans introduire de risque d'hallucination générative.
   - **Génération & RAG (`P10`–`P13`) :** brouillon guidé (`P10`), extraction sur pièces hétérogènes (`P11`), RAG avec citations et abstention (`P12` — évaluer récupération et génération séparément, Ch. 20), requête structurée lecture seule (`P13`).
   - **Fine-tuning / ajustement supervisé (`P14`) :** uniquement si une erreur comportementale stable persiste malgré consignes/exemples évalués (`P10`/`P12`), avec corpus étiqueté gouverné (`EAP-07`, `RSK-DA01`), budget de maintien et ré-entraînement sur changement de modèle (`7F`).
   - **Workflow déterministe avec étape IA (`P15`) :** ordre des étapes fixe avec interprétation linguistique localisée — à privilégier systématiquement avant tout agent dynamique.
   - **Agentique / multi-agents (`P16`–`P18`) :** uniquement si les résultats intermédiaires dictent réellement l'étape suivante (`P16`), si une action contrôlée idempotente est isolée dans un mandat d'écriture dédié (`P17`, `L04`, `L21`), ou si la séparation stricte d'expertises/droits l'impose (`P18`).
3. **Évaluer local, hybride et cloud à égalité (`EAP-03`) :** comparer hébergement local/sur site, hybride (ex. Entra ID/OIDC + registre local `P03` + Kafka `P04` + APIs métier + service distant si autorisé) et cloud qualifié selon classification, résidence, latence et réversibilité.
4. **Justifier explicitement inclusions ET exclusions :** pour chaque famille écartée dès le départ (ex. `P14`, `P16`–`P18`, cloud public), consigner le motif factuel (contrainte éliminatoire, sur-complexité sans gain attendu, absence de données étiquetées, hors périmètre `G01`).

---

## 2. Qualification du patrimoine d'entreprise en 6 dimensions (`REV-R11`)

Pour chaque brique mobilisée par une option (Kafka, Microsoft Entra ID / OIDC, registre d'habilitations, APIs métier, moteurs de recherche, plateformes de données, hébergement local/hybride/cloud, services IA), qualifier séparément :

1. **`enterprise_policy_status`** (`mandatory` | `approved` | `preferred` | `unknown` | `forbidden`) — réutilisé directement depuis `profile.yaml` / `G01` ;
2. **`confirmed_existence`** (`confirmed` | `absent` | `unknown`) — déployée réellement dans le périmètre concerné ;
3. **`mandate_availability`** (`available` | `unavailable` | `conditional` | `unknown`) — capacité, équipe, environnement et calendrier disponibles pour ce mandat ;
4. **`usage_authorization`** (`authorized` | `denied` | `pending_approval` | `unknown`) — autorisée pour cette finalité, cette classification et ses dérivés (`EAP-07`, `L02`/`L04`/`L10`/`L15`) ;
5. **`technical_suitability`** (`suitable` | `partial` | `unsuitable` | `unassessed`) — adéquation latence, fraîcheur, droits, volume ;
6. **`supporting_evidence`** (`EV-xxx`, propriétaire, date ou `unknown`).

> **Règle d'admissibilité :** une capacité `approved` en politique mais `unverified` en autorisation d'usage ou `absent` en preuve maintient l'option en état **à instruire** — jamais « admissible confirmée ».

---

## 3. Les 11 dimensions d'évaluation comparative (`7D`, `7B`, `5L`, `7F`)

| # | Dimension | Critères `7D` / Risques `7B` clés | Points obligatoires de comparaison |
|---|---|---|---|
| **1** | **Valeur métier et qualité par segment** | `M7D-04`, `M7D-05`, `M7D-08`–`13` | Séparer cas courants, exceptions graves et erreurs critiques ; ne jamais masquer une régression sur exceptions derrière une bonne moyenne. |
| **2** | **Sécurité et classification des informations** | `M7D-01`–`03`, `EAP-07`, `RSK-R01`–`RSK-R05`, `RSK-DA02` | Héritage de classe sur tous les dérivés (prompts, extraits, vecteurs, index, caches, journaux), défense contre injection (`RSK-R05`), authN Entra ID ≠ authZ documentaire `P03`. |
| **3** | **Confidentialité et résidence des données** | `M7D-01`, `RSK-R06`, `RSK-DA01`, `RSK-DA03` | Localisation effective des traitements, routes secondaires/repli, conservation/rétention, interdiction d'apprentissage non autorisé (`L10`, `L15`). |
| **4** | **Cohérence éventuelle et fraîcheur** | `M7D-10`, `RSK-R02`, `RSK-R03`, `RSK-DC01`–`05` | Délai de propagation Kafka (`P04`)/index/caches, gestion des désordres/doublons/suppressions et délai maximal d'effet d'une révocation de droit. |
| **5** | **Fiabilité, disponibilité et résilience** | `M7D-19`, `M7D-21`, `RSK-OP01`, `RSK-OP02` | Mode dégradé, quotas/throttling, bascule testée vers un repli sans IA (`P01`–`P06`) ou humain (`K20`), sans perte de dossier. |
| **6** | **Performance et latence** | `M7D-19`, `M7D-20` | Latence bout en bout (nominale / p95 / pointe), latence sous filtres de droits, débit, effets cache à froid vs à chaud. |
| **7** | **Coûts complets et coûts unitaires** | `M7D-22`, `RSK-CO01`, `RSK-CO02` | Fixes + variables + intégration/migration amortie + exploitation + revue humaine et reprises, dans une même devise/horizon ; zéro double compte ; sensibilité au volume et taux d'exceptions ; **ratio indéfini si dénominateur nul ou inconnu**. |
| **8** | **Exploitabilité et observabilité** | `M7D-16`, `M7D-20`, `RSK-R04`, `RSK-OP03` | Traces corrélées sans exposition de données sensibles (`RSK-R04`), détection de dérive, supervision des rejets de droits et coûts par dossier. |
| **9** | **Maintenabilité et complexité opérationnelle** | `M7D-15`, `M7D-23`, `7F` | Versionnement conjoint (modèle, prompts, règles, corpus, index, outils, jeu de test), charge de ré-évaluation lors des fins de vie modèle (`WCH-07`, `L18`). |
| **10** | **Réversibilité et dépendance fournisseur** | `M7D-21`, `M7D-23`, `RSK-OP02` | Coût et délai de sortie fournisseur, portabilité des index/règles/données, contrat de repli vers l'existant. |
| **11** | **Risques propres aux modèles et agents** | `M7D-11`–`18`, `EAP-09`, `RSK-GE*`, `RSK-AG*`, `RSK-R07`–`RSK-R10` | Hallucinations/abstention, biais par segment/langue, boucles/coût agentique, validation déterministe aux frontières d'outils, idempotence en écriture (`P17`, `L21`). |

Pour **chaque risque pertinent** identifié sur une option, documenter systématiquement le quadruplet : **`ID Risque (RSK-*)` → `Mesure d'atténuation` → `Preuve requise` → `Risque résiduel`**.

---

## 4. Concevoir des expérimentations départageantes (`PB-03`, `PB-06`, `7D`)

Lorsque les faits existants ne suffisent pas à départager les options admissibles :
1. **Isoler la variable testée :** comparer la récupération (`P05` vs `P09`) sur le même corpus/droits avant de comparer la génération (`P12`) sur les mêmes passages (`PB-03`, Ch. 20).
2. **Garantir l'égalité de conditions :** mêmes dossiers synthétiques ou autorisés (séparés du jeu de réglage), même population (courant vs exceptions + témoins de refus/révocation), mêmes droits, même période et même règle de coût.
3. **Formuler des hypothèses réfutables et seuils d'arrêt :** préciser avant l'essai ce qui élimine une variante, ce qui ferait basculer l'arbitrage économique (point de bascule) et qui valide les résultats (`L11` qualité, `L12` fidélité, `L13` perf, `L15` sécu, `L17` coût, `L18` version).
4. **Ne jamais compenser un blocage :** une variante qui échoue à un contrôle éliminatoire reste écartée même si son coût unitaire est inférieur ; une preuve absente maintient la variante **à instruire**, jamais **admissible**.

---

## 5. Questionnement décisionnel neutre et adaptation interlocuteur (`REV-R14`–`REV-R18` sous garde-fou `AC05`)

Lorsque des lacunes dans `G01` empêchent de borner les options admissibles ou le protocole d'essai :
1. **Priorisation qualitative (`REV-R15`, `REV-R16`) :** ne poser que les `0` à `3` questions `Blocking` ou `High decision value` susceptibles de modifier l'admissibilité d'une variante ou le protocole d'essai — sans jamais redemander ce qui figure déjà dans `G01` ou `profile.yaml`, sans formule numérique arbitraire et sans exposer de *chain-of-thought*.
2. **Options de réponse expertes et neutres (`REV-R14.1`, `REV-R17`) :** contextualiser les options de clarification (ex. régime temps réel vs lot, disponibilité d'un jeu de test étiqueté, périmètre d'hébergement admissible) en indiquant leurs conséquences comparatives factuelles, avec `Information inconnue`, `Reporter`, `Autre réponse libre`, notation courte (`C et D`) et **`recommended_answer: null`** sur toute question factuelle.
3. **Adaptation interlocuteur (`REV-R14.3`, `REV-R18`) :** ajuster la concision selon les préférences **`Guided`**, **`Collaborative`** *(défaut)* ou **`Expert`** sans inférer d'autorité `5L` ; utiliser un langage métier naturel dans le dialogue tout en maintenant la traçabilité canonique complète dans `G08_comparison.csv` et le dossier comparatif.
4. **Neutralité `AC05` inviolable :** contrairement au cadrage `frame-mandate` où une piste de cadrage contestable peut être proposée (`REV-R14.2`), **`compare-options` s'interdit strictement toute recommandation d'architecture gagnante, tout classement préférentiel et tout texte prescriptif** susceptible de biaiser la contre-revue indépendante `REX` ou d'empiéter sur `challenge-and-recommend`.
