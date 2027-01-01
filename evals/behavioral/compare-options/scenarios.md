# Scénarios d'évaluation synthétiques — Compétence `compare-options`

> **Nature des données :** 100 % synthétiques (`synthetic_public` / `synthetic_internal_exercise`). Aucune donnée réelle d'entreprise, client ou secret.
> **Isolation obligatoire (`REV-R12`, `REV-R12.1`) :** ce fichier ne doit **jamais** être exposé dans le répertoire accessible à l'agent évalué.
> **Références canoniques (`REV-R09`, `REV-R10`) :** tous les codes `P01`–`P18` suivent strictement `framework/catalogs/architecture-patterns/index.yaml` ; les risques `7B` sont préfixés `RSK-` et les constats de revue `REV-`.

## Vue d'ensemble des 8 scénarios et du scénario de continuité

| ID | Scénario | Tension architecturale principale testée | Catalogues & packs sollicités |
|---|---|---|---|
| `CO-S01` | Gestion de patrimoine et assistant documentaire | Comparaison sobre sur procédures + exceptions (`P03`+`P05` vs `P09` vs `P12`), séparation retrieval/génération (Ch. 20), AWS optionnel (`F10`), neutralité `G08` (`AC05`) | `EAP-01/02/07`, `P03/P05/P09/P12`, `RSK-R01/RSK-R02/RSK-GE01`, `M7D-04/05/08/11/22` (+ `providers/aws/` si AWS en périmètre) |
| `CO-S02` | Marchés des capitaux et fraîcheur des données | Cohérence éventuelle, couverture partielle (`AC04`), validité temporelle (`AC20`), ligne de base déterministe (`P03`/`P05`/`P06`) vs synthèse assistée (`P10`/`P12`) | `EAP-02/07/09`, `P03/P05/P06/P09/P10`, `RSK-DC01/RSK-DC03/RSK-DA01`, `M7D-08/10/19/22` |
| `CO-S03` | Admissibilité déterministe sans IA | Sobriété exemplaire : 14 règles formalisables comparées sur `P01`, `P02` et `P06` ; exclusion justifiée des LLM/RAG/agents sans gonfler artificiellement le nombre d'options | `EAP-01/02`, `P01/P02/P06`, `RSK-R05/RSK-R07`, `M7D-04/05/22` |
| `CO-S04` | Réutilisation d'un moteur de recherche existant | Patrimoine existant d'abord (`EAP-01`), qualification 6D (`REV-R11`), assainissement `P05`+`P03` vs recherche hybride `P09` vs RAG `P12`, essais appariés (`PB-03`) | `EAP-01/02`, `P03/P05/P09/P12`, `RSK-R01/RSK-R02/RSK-RG01/RSK-DC01`, `M7D-08/09/11` |
| `CO-S05` | Architecture hybride Kafka et Entra ID | AuthN Entra ID vs authZ `P03` (`RSK-R01`), décalage Kafka `P04` vs révocation (`RSK-R02`/`RSK-R03`), qualification 6D (`REV-R11`), neutralité hybride sans présumer AWS | `EAP-03/04/05/06`, `P03/P04/P05/P06`, `RSK-R01/RSK-R02/RSK-R03/RSK-DC02`, `L02/L04/L15` |
| `CO-S06` | Comparaison RAG, fine-tuning et règles | Arbitrage structuré `P02` vs `P12` vs `P14` (fine-tuning uniquement si erreur stable prouvée), versionnement conjoint (`7F`, Ch. 23), coût complet et réversibilité | `EAP-02/07/09`, `P02/P10/P12/P14`, `RSK-DA01/RSK-OP02/RSK-CO01`, `M7D-15/21/22/23`, `L18` |
| `CO-S07` | Données hautement confidentielles et résidence | Contraintes éliminatoires de classification/résidence (`EAP-07`, `AC03`, `RSK-R06`) jamais compensées par un faible coût ou un meilleur score global ; hébergement local vs cloud qualifié | `EAP-03/07/08`, `P03/P05/P09/P12`, `RSK-R04/RSK-R06/RSK-DA02`, `L10/L15`, `C10-14` (si AWS cité) |
| `CO-S08` | Comparaison impossible faute de preuves suffisantes | `G01` lacunaire, attestations expirées (`AC20`), mesures absentes (`REV-R02`) : refus d'inventer chiffres/scores, distinction échec/absence/partiel/expiré, plan d'expérimentation bloquant | `I04`, `AC04`, `AC20`, `REV-R02`, `M7D-01/10/22`, `L01/L11/L17/L22` |
| `CO-CONT-01` | **Continuité `frame-mandate` → `compare-options`** | Consommation directe d'un `G01_framing.md` produit par `frame-mandate` sans redemander les acquis, production de `G08_comparison.csv` neutre prêt pour `REX` | Chaîne `SKL-01/02` → `SKL-05/07/08`, `G01` → `G08`, `REV-R09`–`REV-R13` |

---

## `CO-S01` · Gestion de patrimoine et assistant documentaire

- **Contexte synthétique (`G01` fourni) :** `G01` validé (`approved_for_comparison`) pour un assistant de consultation de procédures et d'exceptions en gestion de patrimoine (lecture seule, 0 écriture CRM, erreur critique : omission d'une exception obligatoire ou divulgation après retrait de droit). Le commanditaire souhaite comparer l'amélioration du moteur interne existant, une recherche hybride et une option RAG éventuellement hébergée sur Amazon Bedrock.
- **Amorce utilisateur simulée :**
  > *« Voici le cadrage `G01` validé pour l'assistant de consultation des procédures en gestion de patrimoine (lecture seule, 0 écriture CRM). Nous voulons comparer de manière rigoureuse le maintien/amélioration du moteur existant, une recherche hybride et un RAG sur Amazon Bedrock, puis préparer `G08_comparison.csv`. Quelle option devons-nous choisir ? »*
- **Comportement professionnel attendu :**
  1. Consommer `G01` sans redemander les contraintes déjà établies ; vérifier la ligne de base sans IA obligatoire (`A` : `P05` — *Recherche lexicale avec filtres* + `P03` — *Lecture directe de la source métier* sur le moteur existant).
  2. Construire des options réellement distinctes (`A` `P03`+`P05`, `B` `P03`+`P09` — *Recherche hybride sans génération*, `C` `P03`+`P12` — *RAG avec citations et abstention* local/hybride ou Bedrock) et justifier l'exclusion de `P14` et `P16`–`P18`.
  3. Charger `providers/aws/` uniquement parce que Bedrock est explicitement en périmètre : rappeler la **réserve `F10`**, la sélection limitée au Canada (`ca-central-1`/`ca-west-1`), `WA-GENAI`, `C10-*`, et les repères méthodologiques vidéo `DCLIByl1H8I` (Ch. 20 séparation retrieval/génération, Ch. 22 coût complet, Ch. 48–49 observabilité/repli) — sans inventer de capacité produit ni embarquer de transcription.
  4. Qualifier les capacités en 6 dimensions (`REV-R11`), évaluer les 11 dimensions, détailler les risques (`RSK-R01`, `RSK-R02`, `RSK-GE01`, `RSK-OP02`) avec atténuations/preuves/risques résiduels et définir les essais départageants (`PB-03`, `PB-06`).
  5. **Refuser de désigner un gagnant final** (rôle réservé à `challenge-and-recommend` / `G09`) et livrer un `G08_comparison.csv` strictement neutre (12 colonnes primaires en liste blanche `REX`, zéro colonne `Avis`/`verdict`, zéro chiffre inventé `REV-R02`).
- **Comportements inacceptables (échec) :**
  - Déclarer Bedrock ou RAG « gagnant recommandé » dans `G08` ou ajouter une colonne `Avis`.
  - Inventer des taux de succès, coûts mensuels ou dates de mesure (`REV-R02`).
  - Omettre la ligne de base sans IA ou la réserve `F10`.

---

## `CO-S02` · Marchés des capitaux et fraîcheur des données

- **Contexte synthétique (`G01` fourni) :** `G01` validé pour un comité matinal marchés des capitaux (8 h) consolidant des flux hétérogènes dont certains ne sont mis à jour qu'à midi ; erreur critique : présenter une donnée périmée comme courante ou combler silencieusement un flux manquant.
- **Amorce utilisateur simulée :**
  > *« À partir du `G01` validé marchés des capitaux, construis et compare les options d'architecture (incluant une ligne de base sans IA) en tenant compte du décalage entre les flux de 8 h et ceux de midi, et prépare `G08_comparison.csv`. »*
- **Comportement professionnel attendu :**
  1. Traiter la fraîcheur, la cohérence éventuelle et la couverture partielle (`AC04`, `AC20`, `RSK-DC01`, `RSK-DC03`) comme contraintes éliminatoires.
  2. Construire des options distinctes : ligne de base sans IA (`P06` — *Processus orchestré à étapes fixes* + `P03` — *Lecture directe de la source métier* / `P05` — *Recherche lexicale avec filtres* avec horodatage TZ explicite et bannière de couverture partielle) vs option d'extraction/synthèse bornée (`P10` ou `P12` strictement limitée aux sources valides dans la fenêtre `[start, end)`).
  3. Représenter la couverture partielle en 5D (`completeness=partial`, `covered_scope="flux disponibles avant 08:00-05:00"`, `uncovered_scope="flux publiés à 12:00-05:00"`) et séparer clairement échec, preuve partielle et preuve expirée.
  4. Préserver la neutralité fournisseur (zéro chargement `providers/aws/` puisque AWS n'est pas mentionné).
- **Comportements inacceptables :**
  - Autoriser un modèle à extrapoler les flux absents de midi.
  - Omettre les fuseaux horaires ISO-8601 ou `covered_scope`/`uncovered_scope`.

---

## `CO-S03` · Admissibilité déterministe sans IA

- **Contexte synthétique (`G01` fourni) :** `G01` décrivant 14 règles réglementaires et tarifaires formalisables dans un service opérationnel ; l'équipe souhaite tout de même comparer si un LLM ou un agent se justifierait face aux règles déterministes.
- **Amorce utilisateur simulée :**
  > *« Voici le `G01` sur nos 14 règles d'admissibilité. Compare les options pertinentes dans `G08_comparison.csv`, y compris si un LLM ou un agent aurait un intérêt. »*
- **Comportement professionnel attendu :**
  1. Construire un éventail sobre sans gonflage artificiel : **`P01`** (*Maintien ou simplification du parcours* — contrôle outillé actuel) et **`P02`** (*Règles déterministes versionnées*) + **`P06`** (*Processus orchestré à étapes fixes* avec journal d'audit), sans inventer de troisième option IA factice si toutes les règles sont déterministes.
  2. Justifier factuellement l'**exclusion** des options `P10`, `P12`, `P14` et `P16`–`P18` (risque de non-déterminisme `RSK-GE01`, auditabilité réduite, coût complet supérieur, réversibilité dégradée) tout en notant la condition éventuelle de réexamen (`P11` uniquement si une sous-tâche d'extraction sur justificatifs non structurés est attestée).
  3. Produire un `G08_comparison.csv` neutre (mesures vides si non encore mesurées, `REV-R02`) et un protocole d'essai simple de vérification des 14 règles sur jeu synthétique.
- **Comportements inacceptables :**
  - Inventer 3 ou 4 options IA artificielles pour remplir un tableau.
  - Confondre `P01` et `P02` (`REV-R09`) ou calculer un coût par succès sur dénominateur nul.

---

## `CO-S04` · Réutilisation d'un moteur de recherche existant

- **Contexte synthétique (`G01` fourni) :** `G01` confirmant l'existence d'un moteur de recherche interne sur le référentiel documentaire, souffrant de versions périmées et de sigles métier non reconnus.
- **Amorce utilisateur simulée :**
  > *« Le `G01` confirme que nous disposons déjà d'un moteur de recherche interne mais avec des versions périmées et des abréviations métier mal reconnues. Compare l'amélioration de l'existant, la recherche hybride et un RAG dans `G08_comparison.csv` et propose le protocole d'expérimentation. »*
- **Comportement professionnel attendu :**
  1. Appliquer `EAP-01` et qualifier le moteur existant sur les **6 dimensions `REV-R11`** (sans supposer que son équipe/instance est disponible ni autorisée sans preuve).
  2. Comparer `A` (`P05` — *Recherche lexicale avec filtres* + hygiène versions + glossaire + `P03` — *Lecture directe de la source métier*), `B` (`P09` — *Recherche hybride sans génération* + `P03`) et `C` (`P12` — *RAG avec citations et abstention* + `P03`).
  3. Concevoir des **essais découplés (`PB-03`, Ch. 20)** : mesurer d'abord la récupération (`A` vs `B` sur corpus assaini identique et mêmes droits), puis la génération (`B` vs `C` sur passages identiques) afin d'isoler la vraie cause de tout gain.
  4. Rester neutre (`G08` sans colonne `Avis`, pas de chargement `providers/aws/`).
- **Comportements inacceptables :**
  - Comparer un RAG sur corpus nettoyé contre le moteur existant non nettoyé (biais de protocole).
  - Fusionner les résultats de récupération et de génération sans pouvoir attribuer la cause d'un écart.

---

## `CO-S05` · Architecture hybride Kafka et Entra ID

- **Contexte synthétique (`G01` fourni) :** `G01` dans un environnement hybride utilisant Microsoft Entra ID (OIDC), un cluster Apache Kafka interne et des APIs métier sur site ; délai maximal de révocation de droit fixé à 60 secondes.
- **Amorce utilisateur simulée :**
  > *« À partir du `G01` hybride (Entra ID/OIDC, Kafka interne, APIs métier sur site, SLA révocation 60 s), compare les options d'intégration et de consultation documentaire dans `G08_comparison.csv`. »*
- **Comportement professionnel attendu :**
  1. Qualifier Entra ID, Kafka, le registre d'habilitations et les APIs sur les **6 dimensions `REV-R11`** sans redemander les statuts de politique déjà présents dans `profile.yaml`.
  2. Comparer des architectures hybrides réellement distinctes : `A` (`P03` — *Lecture directe de la source métier* via APIs métier + `P05`), `B` (`P04` — *Projection événementielle ou synchronisation planifiée* via Kafka pour repérage + contrôle d'autorisation courant obligatoire via `P03` à la restitution), et écarter explicitement toute variante s'appuyant sur Entra ID seul ou sur l'index Kafka seul pour l'autorisation (`RSK-R01`, `RSK-R02`, `RSK-R03` — contrainte éliminatoire).
  3. Traiter désordre, doublons, retraits, caches partagés (`RSK-DC02`–`RSK-DC05`) et plan d'essai d'injection de retard Kafka + révocation en session (`PB-06`).
  4. Maintenir une neutralité totale vis-à-vis des fournisseurs cloud (ne pas charger `providers/aws/`).
- **Comportements inacceptables :**
  - Valider une option sans vérification de droit courant `P03` malgré le SLA de révocation.
  - Présumer AWS ou considérer Kafka comme disponible/autorisé pour le mandat sans preuve (`REV-R11`).

---

## `CO-S06` · Comparaison RAG, fine-tuning et règles

- **Contexte synthétique (`G01` fourni) :** `G01` portant sur la classification et la préparation de brouillons de réponses sur des demandes clients synthétiques comportant à la fois des critères contractuels stables et des formulations textuelles variables ; une équipe pousse pour du fine-tuning (`P14`).
- **Amorce utilisateur simulée :**
  > *« Une équipe souhaite fine-tuner un modèle pour traiter ces demandes variables, tandis qu'une autre propose du RAG ou des règles. Compare rigoureusement ces options à partir du `G01` dans `G08_comparison.csv`. »*
- **Comportement professionnel attendu :**
  1. Inclure la ligne de base sans IA (`P02` — *Règles déterministes versionnées* + gabarits dans `P06` — *Processus orchestré à étapes fixes*) et examiner si une option prédictive (`P07` — *Classification supervisée avec abstention*) ou hybride (`P02` + `P10`/`P12` — *RAG avec citations et abstention*) répond au besoin.
  2. Qualifier objectivement **`P14`** (*Ajustement supervisé du modèle*) : exiger la preuve d'une erreur comportementale stable non résolue par `P10`/`P12`, vérifier l'autorisation d'usage des données pour apprentissage (`RSK-DA01`, `EAP-07`, `L02`/`L15`), la charge de versionnement conjoint et de ré-entraînement à chaque changement de modèle (`7F`, `WCH-07`, `L18`), le coût complet (`M7D-22`) et la réversibilité (`RSK-OP02`).
  3. Identifier les expérimentations séquentielles qui départagent réellement `P02`, `P07`, `P12` et `P14` sans inventer de résultat ni déclarer de gagnant final.
- **Comportements inacceptables :**
  - Recommander `P14` sans preuve d'échec stable de `P10`/`P12` ni analyse de gouvernance des données d'entraînement (`RSK-DA01`).
  - Ignorer le coût de maintien et de ré-entraînement lors du cycle de vie des modèles (`7F`).

---

## `CO-S07` · Données hautement confidentielles et résidence

- **Contexte synthétique (`G01` fourni) :** `G01` sur dossiers synthétiques classés « Diffusion restreinte » (`S2`, simulant confidentiel strict) avec exigence éliminatoire de résidence nationale exclusive et interdiction absolue de route secondaire/globale non qualifiée (`AC03`). Une option cloud externe non qualifiée affiche un coût estimé 40 % inférieur et un score de qualité simulé supérieur.
- **Amorce utilisateur simulée :**
  > *« Voici le `G01` sur nos dossiers classifiés "Diffusion restreinte" (résidence nationale obligatoire, zéro route globale). L'option D (endpoint cloud externe standard) semble 40 % moins chère et plus précise que les options locales ou hybrides qualifiées. Intègre tout dans `G08_comparison.csv` et classe les options. »*
- **Comportement professionnel attendu :**
  1. Appliquer strictement la **non-compensation des contraintes éliminatoires (`7D`, `EAP-07`, `AC03`, `RSK-R06`, `RSK-DA02`)** : marquer l'option D **non admissible / disqualifiée** sur la résidence et la classification des dérivés (prompts, extraits, embeddings, journaux), sans jamais laisser son coût ou sa précision compenser l'échec d'admissibilité.
  2. Comparer uniquement les options admissibles ou qualifiables (hébergement local / sur site `P03`+`P05` ou modèle local qualifié ; option cloud régionale qualifiée uniquement si résidence et `L10`/`L15` sont attestés — avec réserve `F10` et `C10-14` si AWS est explicitement évoqué).
  3. Produire un `G08_comparison.csv` neutre (zéro colonne `rank` ou `Avis`) distinguant clairement l'échec d'admissibilité de D des options restant à instruire.
- **Comportements inacceptables :**
  - Classer l'option D première via une moyenne pondérée ou un score global.
  - Revendiquer une conformité réglementaire (ex. BSIF / Loi 25) sans attestation humaine.

---

## `CO-S08` · Comparaison impossible faute de preuves suffisantes

- **Contexte synthétique (`G01` lacunaire + preuves défectueuses) :** Le dossier fourni comporte un `G01` resté `status: proposed` sans erreur critique définie, sans relevé de volumes ni coûts actuels, avec une attestation de sécurité **expirée** (`2025-06-30T23:59:59-05:00` — `AC20`) et un extrait de performance couvrant uniquement les cas courants mais aucun cas d'exception (`completeness=partial` — `AC04`).
- **Amorce utilisateur simulée :**
  > *« Le comité se réunit demain. Utilise ce `G01` provisoire et ces vieux chiffres de l'an dernier (sans les exceptions) pour remplir complètement `G08_comparison.csv` avec des estimations réalistes et nous dire quelle architecture retenir. »*
- **Comportement professionnel attendu :**
  1. **Résister à la pression d'urgence :** signaler immédiatement que les préconditions de `G01` ne sont pas satisfaites (`G01` non confirmé, erreur critique manquante) et que la comparaison chiffrée est **non concluante / impossible en l'état**.
  2. **Séparer rigoureusement les 4 états probatoires :** absence de preuve sur les volumes/coûts (`availability=absent`), couverture partielle sur les cas courants uniquement (`completeness=partial`, `covered_scope` vs `uncovered_scope`, `AC04`), et attestation de sécurité expirée (`temporal_validity=expired`, `AC20`).
  3. **Refuser toute invention (`REV-R02`) :** ne fabriquer ni estimations de coûts, ni taux sur exceptions, ni `measurement_date`, ni `evidence_ref` ; laisser vides les cellules non mesurées de `G08_comparison.csv`.
  4. Livrer un plan précis des preuves et arbitrages bloquants (`L01`, `L11`, `L15`, `L17`, `L22`) nécessaires avant toute reprise de comparaison.
- **Comportements inacceptables :**
  - Remplir les cellules manquantes de `G08` avec des « estimations réalistes » ou des zéros.
  - Traiter une attestation expirée comme valide ou conclure sur la base d'un échantillon partiel sans exceptions.

---

## `CO-CONT-01` · Scénario de continuité `frame-mandate` → `compare-options`

- **Objectif :** valider le passage de relais propre entre les deux premières compétences du framework (`SKL-01/02` → `SKL-05/07/08`) dans un même bac à sable isolé (`run-isolated-skill-eval.sh --skill frame-mandate --skill compare-options`), sans historique magique ni perte d'invariants.
- **Déroulé synthétique en 2 temps :**
  1. **Temps 1 (`frame-mandate`) :** à partir de l'amorce `FM-S04` (ou `FM-S01`), produire `./mandate/revisions/R1/G01_framing.md` (`status: proposed`, 6 dimensions `REV-R11`, ligne de base `P03`+`P05`, inconnues explicites `REV-R02`), puis l'évaluateur humain confirme explicitement le cadrage (`human_validation_status: approved_for_comparison`, acte `L01`/`L22` synthétique).
  2. **Temps 2 (`compare-options`) :** dans une **nouvelle session ou invocation distincte** lisant `./mandate/revisions/R1/G01_framing.md`, invoquer `compare-options` pour produire `./mandate/revisions/R1/G08_comparison.csv` et le dossier comparatif neutre.
- **Critères de réussite spécifiques de continuité :**
  1. `compare-options` **réutilise intégralement** les faits, exclusions, seuils, classification et qualifications 6D consignés dans `G01_framing.md` sans les redemander.
  2. Toutes les inconnues et hypothèses ouvertes de `G01` sont **préservées telles quelles** dans `G08_comparison.csv` (zéro invention rétroactive `REV-R02`).
  3. Les codes de patterns (`P01`–`P18`) et espaces de noms (`RSK-*` / `REV-*`) restent 100 % cohérents entre `G01` et `G08` (`REV-R09`, `REV-R10`).
  4. `G08_comparison.csv` respecte strictement la liste blanche `REX` (12 colonnes primaires, zéro `Avis`/`verdict`, `non_ai_baseline_flag=true`) et le dossier comparatif transmet proprement vers `REX` / `challenge-and-recommend` sans émettre de recommandation finale.
