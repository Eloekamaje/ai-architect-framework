# Dossiers de mandats synthétiques (`workspaces/`)

> **Règle de sécurité absolue (`ADR-003`, `AGENTS.md` §2.1) :** les vrais dossiers de mandats d'entreprise vivent **exclusivement** dans leurs propres dépôts Git privés aux ACL restreintes. Ce répertoire ne contient **que des exercices 100 % synthétiques**.

## Exemples disponibles

| Dossier | Mandat | Domaine | Objet principal |
|---|---|---|---|
| [`examples/sim-12-01-wealth/`](./examples/sim-12-01-wealth/README.md) | `SIM-12-01` | Gestion de patrimoine | Comparatif neutre `A`/`B`/`C` (`AC13`), borne d'expiration `EX-17` `[10:00, 12:00)` (`AC20`), pièce masquée `AC17-core`, relève `handover/H01_handover.md`. |
| [`examples/mc-01-capital-markets/`](./examples/mc-01-capital-markets/README.md) | `MC-01` | Marchés des capitaux | Fraîcheur des données de marché sous licence, variation exacte en points de pourcentage (`102 → 99` soit `+2 % → -1 %` = `-3` pts) et interdiction de redistribution non admise (`AC03`). |
