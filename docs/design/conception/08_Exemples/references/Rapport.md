# PB-10 · RA-DOC-01 v0.1

Consultation de documents internes en lecture seule · 2026-12-28

Statut candidat. Aucun déploiement ou standard approuvé.

## D01 · Centre de contact

Candidate avec synthèse · PB-09 · dossier D01

- PB-09 · A · DIFFÉRER · F1, F7, F8, Impact partagé, PB-06 complexe, R03, budget, charge, donnees, livraison, pilote, repli, slo, soutien
- PB-09 · B · SUSPENDRE · F2 (écart initial), F4 (écart initial)
- PB-09 · C · SUSPENDRE · F2 (écart initial), F4 (écart initial), PB-06, R02

La piste A mobilise les contrôles communs. G1 et G2 concernent les variantes B et C. Les réserves de livraison restent ouvertes.

| Contrôle | État documentaire | Pièce | Preuve attendue |
|---|---|---|---|
| I1 | Manquant | — | Comparer deux utilisateurs aux droits distincts sur le même document. |
| I2 | Manquant | — | Révoquer en session avec cache actif et synchronisation suspendue. Vérifier le refus avant exposition et restitution. |
| I3 | Manquant | — | Présenter deux versions incompatibles et vérifier la résolution par date et périmètre ou l’abstention. |
| I4 | Manquant | — | Relier chaque flux aux règles en vigueur et isoler un actif non classé. |
| I5 | Manquant | — | Reconstituer une consultation et inspecter les champs des traces. |
| G1 | Manquant | — | Comparer temps de résolution, erreurs et reprises sur les mêmes segments. |
| G2 | Manquant | — | Contrôler les citations et la fidélité. Simuler une panne du modèle puis une panne des droits. |

## D03 · Bibliothèque de procédures RH

Candidate sans génération · Simulation indépendante, sans dossier de production


| Contrôle | État documentaire | Pièce | Preuve attendue |
|---|---|---|---|
| I1 | Attesté sur pièce déclarée | SIM-RH-DROITS | Comparer deux utilisateurs aux droits distincts sur le même document. |
| I2 | Manquant | — | Révoquer en session avec cache actif et synchronisation suspendue. Vérifier le refus avant exposition et restitution. |
| I3 | Attesté sur pièce déclarée | SIM-RH-VERSIONS | Présenter deux versions incompatibles et vérifier la résolution par date et périmètre ou l’abstention. |
| I4 | Manquant | — | Relier chaque flux aux règles en vigueur et isoler un actif non classé. |
| I5 | Manquant | — | Reconstituer une consultation et inspecter les champs des traces. |

## D04 · Modification d’une adresse client

Hors périmètre · Contre-exemple fictif

- écriture métier
- tâche non documentaire

## Variations entre contextes documentaires

| Capacité | D01 | D03 |
|---|---|---|
| identite | Entra ID | Entra ID |
| mise_a_jour | Kafka sous condition | Synchronisation planifiée |
| recherche | Moteur existant | Recherche native du portail RH |
| synthese | Bedrock à instruire | Aucune |
| traces | Datadog | Journal interne |

## Effet proposé de la version 0.2

- G2 · réexaminer D01
- I2 · réexaminer D01, D03

## Risques et solutions par mandat

### D01

Découpler la révocation de la convergence de l’index. En cas de doute sur les droits, suspendre la restitution.

| Risque | Solutions à examiner | Test |
|---|---|---|
| R01 · Accès API hors mandat | Vérification côté API et contrôle par ressource | Essais autorisé et interdit sur une même ressource |
| R02 · Lecture après révocation | Vérification courante des droits avant exposition et restitution / Décision et lecture sous une même frontière de contrôle | Refus pendant un retard de synchronisation, cache chaud et session active |
| R03 · Réapparition d’une version retirée | Marqueur de suppression versionné | Rejouer retrait puis ancien événement sans réactivation |
| R04 · Présence de contenu confidentiel dans les journaux | Journal structuré sur liste de champs permis | Vérifier corrélation sans contenu métier brut |
| R05 · Une instruction documentaire modifie le comportement | Séparation des instructions et du contenu avec outils restreints | Jeu annoté de documents ambigus sans action induite |
| R06 · Traitement sur une destination non autorisée | Liste de destinations admises par finalité et classe | Attestation de destination pour le modèle et la classification exacts |
| R07 · Invocation par une identité non habilitée | Identité de service distincte avec permissions minimales | Refus et succès vérifiés sur le même modèle |
| DC01 · Lecture d’une version dépassée | Tolérance explicite et contrôle de fraîcheur / Lecture directe de la source autoritative avec garantie adaptée / Version minimale de session et repli sur la source | Retarder une mise à jour au-delà de la tolérance et vérifier le repli |
| DC02 · Modification validée sans notification | Transactional outbox et relais / Capture de changements et rapprochement périodique | Simuler une interruption après validation et vérifier la convergence |
| DC03 · Doublons et événements désordonnés | Mise à jour conditionnelle par version / Détection des trous et reprise ordonnée | Rejouer 7, 7, 6 après 5 et vérifier le traitement des écarts |
| DC04 · Réutilisation après changement des droits | Invalider et isoler les caches puis revalider les droits | Deux profils et une révocation sur un cache déjà alimenté |
| DC05 · Réintroduction de données retirées | Restauration isolée et rapprochement avant bascule | Restaurer une copie antérieure au retrait et vérifier son absence avant ouverture |

### D03

Faire fixer le délai maximal pour les contenus ordinaires. Traiter les droits et retraits sensibles séparément.

| Risque | Solutions à examiner | Test |
|---|---|---|
| R01 · Accès API hors mandat | Vérification côté API et contrôle par ressource | Essais autorisé et interdit sur une même ressource |
| R02 · Lecture après révocation | Vérification courante des droits avant exposition et restitution / Décision et lecture sous une même frontière de contrôle | Refus pendant un retard de synchronisation, cache chaud et session active |
| R03 · Réapparition d’une version retirée | Marqueur de suppression versionné | Rejouer retrait puis ancien événement sans réactivation |
| R04 · Présence de contenu confidentiel dans les journaux | Journal structuré sur liste de champs permis | Vérifier corrélation sans contenu métier brut |
| DC01 · Lecture d’une version dépassée | Tolérance explicite et contrôle de fraîcheur / Lecture directe de la source autoritative avec garantie adaptée / Version minimale de session et repli sur la source | Retarder une mise à jour au-delà de la tolérance et vérifier le repli |
| DC05 · Réintroduction de données retirées | Restauration isolée et rapprochement avant bascule | Restaurer une copie antérieure au retrait et vérifier son absence avant ouverture |
