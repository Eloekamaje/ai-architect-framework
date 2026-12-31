# Catalogues de connaissances d'architecture (`framework/catalogs/`)

Ce répertoire constitue le **socle de connaissances neutre et réutilisable** de l'Atelier Architecte IA (Ensemble 1, `ADR-003`). Il est structuré pour une **divulgation progressive** par les futures compétences Agent Skills (`A2`) comme par les architectes humains en mode manuel (`K20`).

> **Neutralité fournisseur stricte :** aucune logique, aucun service propriétaire ni aucune règle spécifique à AWS ou à un autre fournisseur cloud ne figure dans ce répertoire. Lorsqu'un mandat porte sur une cible AWS, charger séparément le pack optionnel [`providers/aws/README.md`](../../providers/aws/README.md).

---

## 1. Parcours de chargement progressif (budget de contexte maîtrisé)

Pour éviter de saturer la fenêtre de contexte d'un assistant :

1. **Étape 1 — Principes d'architecture d'entreprise (systématique) :** lire [`enterprise-principles.yaml`](enterprise-principles.yaml) pour vérifier les capacités déjà présentes dans l'organisation (Entra ID/OIDC, Kafka, APIs, classification, alternatives déterministes) **avant** toute option IA ou cloud.
2. **Étape 2 — Routage par index léger :** ouvrir uniquement [`architecture-patterns/index.yaml`](architecture-patterns/index.yaml) (18 lignes synthétiques `P01`–`P18`), puis charger **le seul module de famille pertinent** :
   - [`deterministic-and-integration.yaml`](architecture-patterns/deterministic-and-integration.yaml) (`P01`–`P06` : sans IA & intégration SI)
   - [`predictive-and-retrieval.yaml`](architecture-patterns/predictive-and-retrieval.yaml) (`P07`–`P09` : classification, score, recherche hybride)
   - [`generative-and-adaptation.yaml`](architecture-patterns/generative-and-adaptation.yaml) (`P10`–`P14` : rédaction, extraction, RAG, requête structurée, adaptation)
   - [`orchestration-and-agentic.yaml`](architecture-patterns/orchestration-and-agentic.yaml) (`P15`–`P18` : chaîne fixe, agent RO, action contrôlée, spécialistes isolés)
3. **Étape 3 — Risques ciblés :** ouvrir [`risks-and-mitigations/pattern-risk-matrix.yaml`](risks-and-mitigations/pattern-risk-matrix.yaml) pour les seuls patterns retenus, puis consulter les fiches correspondantes dans [`risks-and-mitigations/risks.yaml`](risks-and-mitigations/risks.yaml) (36 risques `7B`).
4. **Étape 4 — Critères de comparaison & autorités :** charger [`evaluation-criteria/criteria.yaml`](evaluation-criteria/criteria.yaml) (24 critères `M7D-01`–`M7D-24` + règle `R02` de non-invention) et [`authorities/decision-rights.yaml`](authorities/decision-rights.yaml) (28 actes `L01`–`L28`).
5. **Étape 5 — Gouvernance du savoir :** en cas de changement fournisseur, réglementaire ou interne, consulter [`knowledge-governance.yaml`](knowledge-governance.yaml) et [`../KNOWLEDGE_MAINTENANCE.md`](../KNOWLEDGE_MAINTENANCE.md).

---

## 2. Principes d'architecture d'entreprise non négociables

Tout mandat instruit par le framework doit évaluer systématiquement les **9 principes** formalisés dans [`enterprise-principles.yaml`](enterprise-principles.yaml) :
1. **Patrimoine existant d'abord** (`EAP-01`) — réutiliser les capacités existantes avant d'introduire un nouveau service.
2. **Alternatives déterministes avant l'IA** (`EAP-02`) — simplification de parcours (`P01`), règles versionnées (`P02`), recherche lexicale (`P05`) et workflow fixe (`P06`) constituent la ligne de base obligatoire.
3. **Neutralité d'hébergement (local, hybride, cloud)** (`EAP-03`) — AWS n'est jamais présumé obligatoire ; toute cible cloud doit être justifiée face aux options locales et hybrides.
4. **Plateformes événementielles et Kafka existantes** (`EAP-04`) — évaluer la conservation de Kafka et traiter explicitement délais, ordre, doublons et retraits (`DC01`–`DC05`).
5. **Identité Microsoft Entra ID et OIDC** (`EAP-05`) — s'appuyer sur l'annuaire fédéré existant sans jamais confondre authentification OIDC et autorisation documentaire courante (`R01`/`R02`).
6. **APIs et plateformes d'intégration existantes** (`EAP-06`) — respecter les propriétaires de systèmes sources et la séparation lecture/écriture.
7. **Classification de l'information et filiation des dérivés** (`EAP-07`) — titres, extraits, vecteurs, brouillons et traces héritent de la classification parente tant qu'un déclassement n'est pas autorisé (`DA02`, `L10`, `L15`).
8. **Standards d'architecture d'entreprise** (`EAP-08`) — appliquer les statuts de contrainte (`mandatory`, `approved`, `preferred`, `unknown`, `forbidden`) et instruire toute dérogation par `L23`.
9. **Gouvernance des modèles et IA responsable** (`EAP-09`) — fiche d'usage versionnée, segments critiques, équité par population, contestation humaine et revue indépendante (`19G`, `L11`, `L18`, `L24`).

---

## 3. Préservation explicite des inconnues

Les catalogues fournissent des **repères méthodologiques réutilisables**, jamais des preuves de mandat. Toute donnée spécifique au client (seuils numériques, personnes titulaires des actes `L01`–`L28`, qualifications de destination, obligations réglementaires locales) demeure explicitement marquée **`unknown`** jusqu'à fourniture d'une pièce autorisée dans le dossier du mandat.
