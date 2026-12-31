# Retour d’expérience · D01 · 2026-12-28

**D01 · Campagne fictive D01-E1.** A-v1 fournit des extraits, B-v1 une synthèse et C-v1 une autre configuration de synthèse. Citer le dossier, la campagne, la variante et le segment avec toute mesure. Les chiffres et avis restent propres à cet essai.

Écart = observation moins cible. Une valeur négative est favorable pour une durée à minimiser. Aucune publication automatique.

| Fiche de retour D01 | Version | Segment | Mesure | Base | Cible | Observé | Écart | Orientation |
|---|---|---|---|---:|---:|---:|---:|---|
| D01 · retour L01 | A-v1 | simple | Durée (min, ↓) | 4,00 | 5,00 | 4,00 | -1,00 | Réserves |
| D01 · retour L02 | A-v1 | complexe | Durée (min, ↓) | 6,50 | 5,00 | 6,50 | 1,50 | Cible manquée |
| D01 · retour L03 | B-v1 | simple | Durée (min, ↓) | 4,00 | 5,00 | 4,20 | -0,80 | Réserves |
| D01 · retour L04 | B-v1 | complexe | Durée (min, ↓) | 6,50 | 5,00 | 4,60 | -0,40 | Réserves |
| D01 · retour L05 | C-v1 | simple | Durée (min, ↓) | 4,00 | 5,00 | 4,00 | -1,00 | Suspension |
| D01 · retour L06 | C-v1 | complexe | Durée (min, ↓) | 6,50 | 5,00 | 4,20 | -0,80 | Suspension |

## D01 · retour L01 · simulation · campagne D01-E1

Pièce — PB-06 · observations.csv · A / simple · Décision — en attente.

Points à traiter — simulation, décision humaine à obtenir.

Séparer les résultats simples et complexes. Un défaut de qualité ne prouve pas que la cause vient de la fraîcheur.

Métier · Revue le 2027-01-28 · Comparer les versions des sources et les réponses attendues avant de modifier la recherche.

- DC01 · Tolérance explicite et contrôle de fraîcheur. Résiduel — Obsolescence pendant la fenêtre autorisée.
- DC01 · Lecture directe de la source autoritative avec garantie adaptée. Résiduel — Mise à jour concurrente après la lecture.
- DC01 · Version minimale de session et repli sur la source. Résiduel — Ne couvre pas les modifications ultérieures des autres utilisateurs.

## D01 · retour L02 · simulation · campagne D01-E1

Pièce — PB-06 · observations.csv · A / complexe · Décision — en attente.

Points à traiter — simulation, décision humaine à obtenir, qualite, minutes.

Séparer les résultats simples et complexes. Un défaut de qualité ne prouve pas que la cause vient de la fraîcheur.

Métier · Revue le 2027-01-28 · Comparer les versions des sources et les réponses attendues avant de modifier la recherche.

- DC01 · Tolérance explicite et contrôle de fraîcheur. Résiduel — Obsolescence pendant la fenêtre autorisée.
- DC01 · Lecture directe de la source autoritative avec garantie adaptée. Résiduel — Mise à jour concurrente après la lecture.
- DC01 · Version minimale de session et repli sur la source. Résiduel — Ne couvre pas les modifications ultérieures des autres utilisateurs.

## D01 · retour L03 · simulation · campagne D01-E1

Pièce — PB-06 · observations.csv · B / simple · Décision — en attente.

Points à traiter — simulation, décision humaine à obtenir, synthese à confirmer.

Mesurer le gain de la synthèse par segment face à A. La destination de synthèse reste à confirmer.

Gouvernance des données · Revue le 2027-01-28 · Vérifier les flux avec PB-08 puis rejouer PB-06 avec les mêmes passages.

- R06 · Liste de destinations admises par finalité et classe. Résiduel — Copies secondaires non inventoriées.

## D01 · retour L04 · simulation · campagne D01-E1

Pièce — PB-06 · observations.csv · B / complexe · Décision — en attente.

Points à traiter — simulation, décision humaine à obtenir, synthese à confirmer.

Mesurer le gain de la synthèse par segment face à A. La destination de synthèse reste à confirmer.

Gouvernance des données · Revue le 2027-01-28 · Vérifier les flux avec PB-08 puis rejouer PB-06 avec les mêmes passages.

- R06 · Liste de destinations admises par finalité et classe. Résiduel — Copies secondaires non inventoriées.

## D01 · retour L05 · simulation · campagne D01-E1

Pièce — PB-06 · observations.csv · C / simple · INC-SIM-01 · Décision — en attente.

Points à traiter — suspendre et instruire PB-11, simulation, décision humaine à obtenir, échec critique REVOQUE, synthese à confirmer.

Proposer un test de retrait des droits pour toute variante partageant ces composants. La cause du défaut reste inconnue.

Identité et intégration · Revue le 2027-01-28 · Rejouer I2 de RA-DOC-01 avec cache actif et synchronisation suspendue. Joindre la preuve du refus à PB-11.

- R02 · Vérification courante des droits avant exposition et restitution. Résiduel — Course entre le dernier contrôle et l’envoi.
- R02 · Décision et lecture sous une même frontière de contrôle. Résiduel — Les copies et flux déjà transmis restent à examiner.
- DC01 · Tolérance explicite et contrôle de fraîcheur. Résiduel — Obsolescence pendant la fenêtre autorisée.
- DC01 · Lecture directe de la source autoritative avec garantie adaptée. Résiduel — Mise à jour concurrente après la lecture.
- DC01 · Version minimale de session et repli sur la source. Résiduel — Ne couvre pas les modifications ultérieures des autres utilisateurs.
- DC04 · Invalider et isoler les caches puis revalider les droits. Résiduel — Un délai d’expiration seul laisse une fenêtre de lecture.

## D01 · retour L06 · simulation · campagne D01-E1

Pièce — PB-06 · observations.csv · C / complexe · INC-SIM-01 · Décision — en attente.

Points à traiter — suspendre et instruire PB-11, simulation, décision humaine à obtenir, échec critique REVOQUE, synthese à confirmer.

Proposer un test de retrait des droits pour toute variante partageant ces composants. La cause du défaut reste inconnue.

Identité et intégration · Revue le 2027-01-28 · Rejouer I2 de RA-DOC-01 avec cache actif et synchronisation suspendue. Joindre la preuve du refus à PB-11.

- R02 · Vérification courante des droits avant exposition et restitution. Résiduel — Course entre le dernier contrôle et l’envoi.
- R02 · Décision et lecture sous une même frontière de contrôle. Résiduel — Les copies et flux déjà transmis restent à examiner.
- DC01 · Tolérance explicite et contrôle de fraîcheur. Résiduel — Obsolescence pendant la fenêtre autorisée.
- DC01 · Lecture directe de la source autoritative avec garantie adaptée. Résiduel — Mise à jour concurrente après la lecture.
- DC01 · Version minimale de session et repli sur la source. Résiduel — Ne couvre pas les modifications ultérieures des autres utilisateurs.
- DC04 · Invalider et isoler les caches puis revalider les droits. Résiduel — Un délai d’expiration seul laisse une fenêtre de lecture.
