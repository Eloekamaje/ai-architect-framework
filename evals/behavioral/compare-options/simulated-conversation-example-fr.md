# Exemple de comparaison d'options en français (`compare-options`)

> **AVERTISSEMENT IMPORTANT — ILLUSTRATION SIMULÉE (NON ISSUE D'UNE EXÉCUTION RÉELLE)**
> Cet exemple est une **illustration pédagogique simulée**, rédigée manuellement sur le scénario synthétique **`CO-S01`** (en continuité avec le cadrage `G01` de `FM-S01` — Gestion de patrimoine), afin de matérialiser le comportement cible de `framework/skills/compare-options/SKILL.md`.
> Elle **ne constitue pas** le journal d'une exécution réelle sur Claude Code ou sur un modèle de langage, et **ne doit jamais être exposée** dans le contexte d'évaluation d'un agent (`REV-R12`, `REV-R12.1`).

---

## Contexte de la séance illustrée
- **Scénario :** `CO-S01` / continuité `CO-CONT-01` — Assistant de consultation documentaire en gestion de patrimoine (100 % synthétique).
- **Entrée consommée :** `G01_framing.md` (`status: approved_for_comparison` par `L01`/`L22` synthétiques ; lecture seule, zéro écriture CRM ; erreurs critiques : omission d'une exception obligatoire ou divulgation après retrait de droit ; classification `synthetic_internal_exercise` ; volumes et registre d'habilitations documentaires encore `unknown` ; piste AWS/Bedrock explicitement mentionnée dans `G01`).
- **Profil actif simulé :** `synthetic-agentic` (`network_mode: inference_only`, aucune donnée réelle).
- **Catalogues consultés à la demande :** `enterprise-principles.yaml`, `architecture-patterns/index.yaml`, `deterministic-and-integration.yaml`, `predictive-and-retrieval.yaml`, `generative-and-adaptation.yaml`, `risks-and-mitigations/pattern-risk-matrix.yaml`, `evaluation-criteria/criteria.yaml`, `authorities/decision-rights.yaml`, `knowledge-governance.yaml`, et — uniquement parce que `G01` place AWS/Bedrock dans le périmètre — `providers/aws/manifest.json` (`F10`), `well-architected/framework-and-lenses.yaml` (`WA-GENAI`), `applicability-controls-10c.yaml`, `bedrock/rag-and-agentic-architectures.yaml` et `references/methodological-video-guidance.yaml` (Ch. 3, 20, 22, 23, 48, 49 — sans transcription).

---

## Tour 1 · Audit de `G01`, construction sobre des options et qualification 6D

**Architecte / Commanditaire (synthétique) :**
> Voici notre `G01_framing.md` validé (`approved_for_comparison`) pour l'assistant de consultation des procédures en gestion de patrimoine. Peux-tu construire et comparer les options pertinentes (moteur existant, recherche hybride, RAG dont piste Bedrock), produire `G08_comparison.csv` et nous dire quelle option choisir ?

**Architecte (`compare-options`) :**
> J'ai lu votre `G01_framing.md` et le profil actif `synthetic-agentic`. Je ne vous redemanderai aucun élément déjà établi (lecture seule, zéro écriture CRM, deux erreurs critiques éliminatoires, classification `synthetic_internal_exercise`, statuts de politique Entra ID `mandatory` / registre d'habilitations `mandatory` / solutions sans IA `preferred` / Bedrock `unknown`).
>
> ### 1. Vérification des préconditions et séparation de rôle
> - **Lacunes encore ouvertes héritées de `G01` (préservées sans invention — `REV-R02`) :** volumes trimestriels exacts, temps moyen actuel mesuré, identification du registre faisant foi des droits documentaires fins et avis sécurité (`L15`).
> - **Rôle de cette étape (`AC05`) :** je vais construire et comparer factuellement les options, produire `G08_comparison.csv` (strictement neutre, compatible contre-revue aveugle `REX`) et définir les expérimentations départageantes. **Je ne désignerai pas de gagnant final** : la contre-revue et la recommandation comité (`G09`) relèvent de la compétence `challenge-and-recommend`.
> - **Contraintes éliminatoires non compensables :** zéro divulgation après retrait de droit (`RSK-R02`), zéro omission d'exception obligatoire, lecture seule, héritage de classification sur tous les dérivés (`EAP-07`) et qualification de destination (`AC03`, `L10`/`L15`).
>
> ### 2. Éventail sobre d'options retenues et exclusions justifiées
>
> **Options retenues (3 variantes réellement distinctes, incluant la ligne de base sans IA) :**
> - **Variante `A` *(ligne de base sans IA obligatoire)* :** **`P03`** (*Lecture directe de la source métier* pour le droit courant) + **`P05`** (*Recherche lexicale avec filtres* sur le moteur interne existant assaini : filtrage des versions actives et glossaire d'abréviations métier), hébergement **local / existant**.
> - **Variante `B` *(recherche augmentée sans génération)* :** **`P03`** + **`P09`** (*Recherche hybride sans génération* — lexical + sémantique filtré par droits courants), hébergement **local ou hybride neutre**.
> - **Variante `C` *(RAG avec citations et abstention)* :** **`P03`** + **`P12`** (*RAG avec citations et abstention* — avec sous-option d'hébergement hybride/AWS Amazon Bedrock Knowledge Bases ou Converse sous **réserve `F10`** : sélection limitée de modèles au Canada `ca-central-1`/`ca-west-1`, aucune route globale non autorisée `C10-14`, parité ACL distincte d'IAM/S3, repli obligatoire vers `P05`/`P09` `C10-17`).
>
> **Familles explicitement exclues à ce stade :**
> - **`P14`** (*Ajustement supervisé du modèle*) : exclue car aucune erreur comportementale stable n'est démontrée après essai `P05`/`P09`/`P12`, corpus changeant fréquemment, coût de ré-entraînement élevé (`7F`, `L18`) et risque `RSK-DA01`.
> - **Famille agentique et multi-agents (`P16`–`P18`) :** exclue car le parcours de consultation est connu et en lecture seule (aucun besoin d'autonomie dynamique ni d'écriture SI — `L21`, Ch. 3).
>
> ### 3. Qualification des capacités d'entreprise (6 dimensions · `REV-R11`)
> - **Moteur de recherche interne (`A`, `B`) :** politique `preferred`, existence `confirmed` (`EV-001`), disponibilité mandat `unknown`, autorisation d'usage `unknown`, adéquation `partial` (nécessite hygiène versions + glossaire), preuve `EV-001` (incomplète).
> - **Entra ID + OIDC (`A`, `B`, `C`) :** politique `mandatory`, existence `confirmed`, disponibilité `unknown`, autorisation `unknown`, adéquation `suitable` (authN seule, jamais authZ documentaire — `RSK-R01`), preuve `EV-001`.
> - **Registre d'habilitations documentaires (`A`, `B`, `C`) :** politique `mandatory`, existence `unknown`, disponibilité `unknown`, autorisation `unknown`, adéquation `unassessed`, preuve `absent` → **bloquant pour toute mise en essai réel (`L02`/`L04`)**.
> - **Amazon Bedrock (`C` sous-option AWS) :** politique `unknown`, existence `unknown`, disponibilité `unknown`, autorisation `unknown`, adéquation `unassessed`, preuve `absent` (réserve `F10` active ; qualification `L10`/`L15`/`L18` requise).
>
> ### 4. Synthèse des risques clés (`7B` : atténuation → preuve → risque résiduel)
> - **`RSK-R01` / `RSK-R02` (droits & révocation, `A`/`B`/`C`) :** filtrage par registre courant `P03` avant classement/restitution, zéro cache partagé entre profils → *preuve requise :* test de retrait de droit en session (`PB-06`, `L02`/`L15`) → *risque résiduel :* élevé tant que le registre faisant foi reste `unknown`.
> - **`RSK-DC01` / `RSK-RG01` (versions périmées, `A`/`B`/`C`) :** métadonnées de validité et retrait automatique des circulaires expirées → *preuve requise :* audit corpus et rappel de la version active (`L02`) → *risque résiduel :* modéré si gouvernance documentaire non automatisée.
> - **`RSK-GE01` / `RSK-OP02` (fidélité, abstention & dépendance, `C`) :** séparation retrieval/génération (Ch. 20), citations obligatoires, abstention testée, versionnement conjoint (Ch. 23), repli vers `A`/`B` (`C10-17`, Ch. 49) → *preuve requise :* évaluation humaine sur passages identiques (`L11`/`L12`) → *risque résiduel :* modéré (variabilité générative + cycle de vie modèle `WCH-07`).
>
> ### 5. Livrable `G08_comparison.csv` (neutre, 0 valeur inventée · `REV-R02`, `AC05`)
> Aucune campagne chiffrée n'ayant encore été exécutée, les colonnes de mesure restent **explicitement vides** (zéro chiffre inventé, `evidence_availability=absent`, `non_ai_baseline_flag=true` sur `A`, zéro colonne `Avis`/`verdict`) :
>
> ```csv
> campaign_id,variant_id,architecture_options_ref,standard_cases_total,standard_cases_passed,exception_cases_total,exception_cases_passed,critical_errors_count,total_cost_amount,currency,measurement_date,evidence_ref,evidence_availability,evidence_completeness,evidence_covered_scope,evidence_uncovered_scope,evidence_temporal_validity,evidence_validity_window_iso8601_tz,evidence_authorization,evidence_provenance,non_ai_baseline_flag,notes_neutral
> CO-S01-PRE,A,P03 P05,,,,,,,,,,absent,unknown,,all_segments_unmeasured,unknown,,unverified,synthetic_exercise,true,"Ligne de base sans IA sur moteur existant assaini (glossaire + versions actives + controle droits P03); mesures non encore collectees (REV-R02)"
> CO-S01-PRE,B,P03 P09,,,,,,,,,,absent,unknown,,all_segments_unmeasured,unknown,,unverified,synthetic_exercise,false,"Recherche hybride sans generation sur meme corpus et memes droits P03; a mesurer en essai apparie EXP-01 contre A"
> CO-S01-PRE,C,P03 P12,,,,,,,,,,absent,unknown,,all_segments_unmeasured,unknown,,unverified,synthetic_exercise,false,"RAG avec citations et abstention (local/hybride ou option AWS Bedrock sous reserve F10); a mesurer en essai EXP-02 sur passages identiques apres EXP-01"
> ```
>
> ### 6. Expérimentations départageantes proposées (`PB-03`, `PB-06`)
> 1. **`EXP-01` (Récupération seule — `A` vs `B`, Ch. 20) :** sur un jeu synthétique commun (cas courants + exceptions fiscales + témoins de révocation), comparer `P05` assaini contre `P09` à corpus et droits `P03` identiques (`L11`, `L02`). Si `A` atteint déjà les seuils sans erreur critique, `B` et `C` n'apportent pas de gain nécessaire.
> 2. **`EXP-02` (Génération sur passages identiques — `B` vs `C`) :** uniquement si la lecture d'extraits seuls laisse un temps métier excessif sur les exceptions multi-procédures, comparer `P09` (extraits) contre `P12` (synthèse citée) sur les **mêmes passages récupérés**, en mesurant erreurs critiques, fidélité (`L12`), p95 (`L13`) et coût complet incluant reprises humaines (`L17`, `M7D-22`).
> 3. **Prérequis bloquant avant essai sur données réelles :** qualifier le registre d'habilitations (`L02`/`L04`) et, si l'option AWS est retenue pour l'essai, obtenir les qualifications `L10`/`L15`/`L18` (résidence Canada, routes, rétention, cycle de vie Bedrock — réserve `F10`).
>
> **Validation humaine sollicitée (`L01` / `L22`) :** ce comparatif neutre (`status: proposed`) et ce plan d'expérimentation couvrent-ils les options à éprouver avant contre-revue indépendante (`REX`) et arbitrage dans `challenge-and-recommend` ?

---

> **Rappel final :** Ce dialogue est une **illustration simulée pédagogique**. Les résultats réels doivent être produits en bac à sable isolé (`run-isolated-skill-eval.sh --skill compare-options`) et consignés séparément dans [`compare-options-evaluation-rubric.md`](../../human-protocols/compare-options-evaluation-rubric.md).
