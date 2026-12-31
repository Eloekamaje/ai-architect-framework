# Contexte du dossier D01

Organisation fictive · exemple pédagogique · version 1.0 · interne · 2026-12-28

Les contraintes applicables priment sur les exemples du plan. Une préférence ne vaut pas autorisation.

## connexion employe

Contrainte de conception — Microsoft Entra ID via OpenID Connect

- Microsoft Entra ID via OpenID Connect · obligatoire · Identité · SIM-ID-01 · 2027-06-30 · Valider connexion et accès à l’API avec jetons distincts.
- Second annuaire autonome · disponible · Plateforme · SIM-CAT-01 · 2027-06-30 · Justifier un annuaire supplémentaire.

## autorisation document

Contrainte de conception — API des habilitations documentaires

- API des habilitations documentaires · obligatoire · Données · SIM-DOC-02 · 2027-06-30 · Révoquer un accès en cours de session avec un index en retard.

## evenement document

Évaluer en premier — Kafka mutualisé

- Kafka mutualisé · prefere · Intégration · SIM-EVT-03 · 2027-06-30 · Mesurer le retard de consommation et rejouer un doublon puis une ancienne version.
- Amazon EventBridge · disponible · Cloud · SIM-CAT-02 · 2027-06-30 · Vérifier le producteur, la reprise, le coût et le support.

## observabilite

Évaluer en premier — Datadog

- Datadog · prefere · Exploitation · SIM-OBS-01 · 2027-06-30 · Vérifier la corrélation sans contenu documentaire.

## synthese

Comparer sans préférence — Amazon Bedrock

- Amazon Bedrock · disponible · Plateforme IA · SIM-IA-01 · 2027-06-30 · Confirmer modèle, région, routage et classification avant essai.
- Service public non référencé · interdit · Sécurité · SIM-IA-02 · 2027-06-30 · Vérifier le refus de transmission.

## recherche

À instruire — aucune référence applicable


# D01 · Faut-il ouvrir le pilote de consultation des procédures ?

Décideur proposé — Responsable du centre de contact, rôle fictif
Mission principale — M4

## Analyse à mener

- AWS Well-Architected · examiner les six piliers de Revue_AWS.md
- Generative AI Lens

Couverture partielle. Joindre les preuves par question.

## PB-08 · Évaluer les risques

S3 S7 · Données, identités et actions
Relier chaque scénario à la prévention, à la détection, à la réponse et à un test négatif.
À livrer — Matrice des contrôles.
Escalader les risques critiques sans preuve.

## PB-06 · Évaluer le prototype

S4 S5 · Hypothèse et jeu validé
Figer seuils et versions, comparer au processus actuel, isoler échecs critiques.
À livrer — Bilan chiffré et prochain essai.
Mesure absente ou résultat simulé à signaler.

## PB-04 · Concevoir un RAG

S6 S3 · Corpus et population
Vérifier fraîcheur et droits, comparer recherche et synthèse, séparer erreurs de récupération et de génération.
À livrer — Flux documentaire et tests.
En cas de droits inconnus, suspendre la restitution.

## PB-03 · Comparer les technologies

S4 S5 · Options et critères
Écarter les incompatibilités, comparer à charge égale, simuler une hausse de volume et la sortie fournisseur.
À livrer — ADR et condition de révision.
Si jeux différents, livrer un protocole.

## PB-07 · Revoir une architecture

S8 S3 · Flux et preuves
Sélectionner les Lens, contester les hypothèses, qualifier les écarts par pilier.
À livrer — Registre et avis contradictoire.
Couverture partielle si référentiel incomplet.

Mesures manquantes. Préparer le protocole uniquement.

## Suite

Renseigner Dossier.md. Avis humain en attente. Aucune autorisation accordée.
