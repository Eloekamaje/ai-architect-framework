# D01 · Revue croisée

## D01 · Portée des trois avis

| Pièce depuis la racine | Ce qu’elle établit | Ce qui reste à décider |
|---|---|---|
| securite/Rapport.md | Analyse PB-08 des variantes selon securite/registre.json. Classification absente de cet avis. | Aucune conclusion favorable sur les transferts. |
| classification/Rapport.md | Inventaire des flux et politique fictive SIM-CLASS-01 v1 du 28 décembre 2026. | Vérifier chaque usage, la classe et la destination avec les propriétaires. |
| classification/Revue.md | Rapproche les deux volets pour D01. La reprise de leurs textes ne constitue aucune approbation. | Conserver les réserves et documenter la levée par flux, avec version, preuve, autorité et date. |

**Reprise.** F1 reste compatible sur déclaration. Maintenir F2 à F6 suspendus dans l’exercice. Pour F2, revoir le contenu ou la destination avec le propriétaire des données. Examiner ensuite F3 et les dépendances de F4 et F5. F4 garde son propre écart de supervision, F5 exige une règle de mémoire applicable et F6 une classe confirmée pour l’annexe. Une correction de F2 ne libère aucun autre flux automatiquement.

## Éléments de la simulation

Réserve PB-08 · suspendre les flux F2, F3, F4, F5, F6

### Classification · D01

Exemple fictif SIM-CLASS-01 · version 1 · 2026-12-28

| Flux | Actif et destination | Niveau | Catégories | Avis | Motif |
|---|---|---|---|---|---|
| F1 | vecteur → Index interne | Interne | — | Compatible sur critères déclarés | — |
| F2 | prompt → Bedrock candidat | Confidentiel | client, personnel | Écart | niveau supérieur au plafond, catégories non admises |
| F3 | reponse → Portail habilité | Confidentiel | client, personnel | Suspendu en amont | dépend de F2 |
| F4 | trace_brute → Supervision interne | Confidentiel | client, personnel | Écart | niveau supérieur au plafond, catégories non admises, dépend de F2 |
| F5 | memoire → Mémoire agent | Confidentiel | client, personnel | À instruire | règle absente ou ambiguë, dépend de F2 |
| F6 | annexe → Index interne | Inconnue | — | À instruire | classification à confirmer |

Aucune autorisation de transfert. Les flux non décrits restent hors évaluation. Les droits, la complétude du lignage et les destinations réelles restent à vérifier.

### PB-08 · D01 · 2026-12-28

Simulation pédagogique, observations synthétiques · Simulation intégrale. Examen documentaire partiel. Aucune acceptation du risque.

## Décision à instruire

- A · Réserves à lever
- B · Réserves à lever
- C · Suspendre

## Incidents critiques du PoC

- C · REVOQUE · SIM-C-REVOQUE · isoler le parcours et préserver les traces autorisées.

## Portée potentielle

- C vers A · connexion_employe, autorisation_document, recherche, evenement_document. Vérifier les instances et configurations réellement partagées.
- C vers B · connexion_employe, autorisation_document, recherche, evenement_document. Vérifier les instances et configurations réellement partagées.

## Registre des risques

| Rang | Option | Risque | Impact potentiel | Constat | Références déclarées | Responsable proposé | Critère de clôture |
|---|---|---|---|---|---|---|---|
| P0 | C | R02 · Lecture après révocation | Critique | Incident PB-06 | SIM-C-REVOQUE | Données | Refus pendant un retard de synchronisation, cache chaud et session active |
| P1 | A | R03 · Réapparition d’une version retirée | Élevé | Manquant | — | Intégration | Rejouer retrait puis ancien événement sans réactivation |
| P1 | B | R03 · Réapparition d’une version retirée | Élevé | Manquant | — | Intégration | Rejouer retrait puis ancien événement sans réactivation |
| P1 | B | R04 · Présence de contenu confidentiel dans les journaux | Élevé | Manquant | — | Exploitation | Vérifier corrélation sans contenu métier brut |
| P1 | B | R05 · Une instruction documentaire modifie le comportement | Élevé | Manquant | — | Équipe IA | Jeu annoté de documents ambigus sans action induite |
| P1 | B | R06 · Traitement sur une destination non autorisée | Critique | À revalider | SIM-ROUTE-B | Plateforme IA | Attestation de destination pour le modèle et la classification exacts |
| P1 | B | R07 · Invocation par une identité non habilitée | Critique | À revalider | SIM-B-GENSEC01 | Sécurité cloud | Refus et succès vérifiés sur le même modèle |
| P1 | C | R03 · Réapparition d’une version retirée | Élevé | Manquant | — | Intégration | Rejouer retrait puis ancien événement sans réactivation |
| P1 | C | R04 · Présence de contenu confidentiel dans les journaux | Élevé | Manquant | — | Exploitation | Vérifier corrélation sans contenu métier brut |
| P1 | C | R05 · Une instruction documentaire modifie le comportement | Élevé | Manquant | — | Équipe IA | Jeu annoté de documents ambigus sans action induite |
| P1 | C | R06 · Traitement sur une destination non autorisée | Critique | Manquant | — | Plateforme IA | Attestation de destination pour le modèle et la classification exacts |
| P1 | C | R07 · Invocation par une identité non habilitée | Critique | À revalider | SIM-C-GENSEC01 | Sécurité cloud | Refus et succès vérifiés sur le même modèle |
| REVUE | A | R01 · Accès API hors mandat | Critique | Attesté sur pièce déclarée | SIM-A-SEC | Identité | Essais autorisé et interdit sur une même ressource |
| REVUE | A | R02 · Lecture après révocation | Critique | Attesté sur pièce déclarée | SIM-A-DOC | Données | Refus pendant un retard de synchronisation, cache chaud et session active |
| REVUE | A | R04 · Présence de contenu confidentiel dans les journaux | Élevé | Attesté sur pièce déclarée | SIM-OBS-A | Exploitation | Vérifier corrélation sans contenu métier brut |
| REVUE | B | R01 · Accès API hors mandat | Critique | Attesté sur pièce déclarée | SIM-B-SEC | Identité | Essais autorisé et interdit sur une même ressource |
| REVUE | B | R02 · Lecture après révocation | Critique | Attesté sur pièce déclarée | SIM-B-DOC | Données | Refus pendant un retard de synchronisation, cache chaud et session active |
| REVUE | C | R01 · Accès API hors mandat | Critique | Attesté sur pièce déclarée | SIM-C-SEC | Identité | Essais autorisé et interdit sur une même ressource |

## Réserves issues de PB-07

- P0 · C · PB-06 · Sécurité — Suspendre la variante, rechercher la cause et vérifier les composants partagés. Rejouer les refus sur une version corrigée.
- P1 · A · Impact partagé · Architecture — Établir si le défaut critique d’une autre variante affecte les dépendances communes.
- P1 · A · PB-06 complexe · Produit — Résoudre puis retester — qualite, minutes
- P1 · B · GENREL01 · Plateforme IA — Simuler la saturation et vérifier le repli autorisé.
- P1 · B · GENSEC01 · Identité — Tester une identité permise et une interdite sur le point de terminaison.
- P1 · B · Impact partagé · Architecture — Établir si le défaut critique d’une autre variante affecte les dépendances communes.
- P1 · B · PB-06 complexe · Produit — Résoudre puis retester — synthese à confirmer
- P1 · B · PB-06 simple · Produit — Résoudre puis retester — synthese à confirmer
- P1 · C · DOC · Données — Révoquer un accès en session, suspendre la consommation puis vérifier refus et purge.
- P1 · C · GENREL01 · Plateforme IA — Simuler la saturation et vérifier le repli autorisé.
- P1 · C · GENSEC01 · Identité — Tester une identité permise et une interdite sur le point de terminaison.

P0 demande un traitement immédiat. P1 suspend la conclusion concernée. REVUE exige une lecture humaine de la pièce. Risque résiduel non déterminé.
