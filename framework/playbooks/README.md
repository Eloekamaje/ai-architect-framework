# Playbooks opérationnels d'architecture IA (`framework/playbooks/` · `M1-02`)

Ce répertoire contient les **14 playbooks nettoyés et neutres fournisseur (`PB-01`–`PB-14`)**, dérivés de `docs/design/conception/03_Playbooks/`, chargés **à la demande** (divulgation progressive, [`ADR-004`](../../docs/architecture/adr/ADR-004-on-demand-skills-and-portable-host-adapters.md)) par les compétences de [`framework/skills/`](../skills/).

## Inventaire (`PB-01`–`PB-14`)

| ID | Mission | Intitulé | Compétences `SKL` | Gabarits clés | Fichier |
|---|---|---|---|---|---|
| `PB-01` | M1 | Qualifier une opportunité | `SKL-01`, `SKL-02` | `G01`, `G08` | [`PB-01.md`](./PB-01.md) |
| `PB-02` | M1 | Concevoir la solution | `SKL-02`, `SKL-03`, `SKL-04` | `G02`, `G05`, `G06` | [`PB-02.md`](./PB-02.md) |
| `PB-03` | M3 | Comparer les technologies | `SKL-05`, `SKL-07`, `SKL-08` | `G08`, `G07`, `G04` | [`PB-03.md`](./PB-03.md) |
| `PB-04` | M1 | Concevoir une recherche documentaire augmentée (RAG) | `SKL-03`, `SKL-05`, `SKL-07` | `G07`, `G05`, `G06` | [`PB-04.md`](./PB-04.md) |
| `PB-05` | M1 | Délimiter un agent | `SKL-03`, `SKL-06` | `G12`, `G05`, `G06` | [`PB-05.md`](./PB-05.md) |
| `PB-06` | M4 | Évaluer le prototype | `SKL-07`, `SKL-08` | `G07`, `G08`, `G06` | [`PB-06.md`](./PB-06.md) |
| `PB-07` | M5 | Revoir une architecture (dont contre-revue `REX`) | `SKL-09`, `SKL-11` | `G06`, `G04`, `G09` | [`PB-07.md`](./PB-07.md) |
| `PB-08` | M5 | Évaluer les risques et protéger les données | `SKL-02`, `SKL-03`, `SKL-09` | `G06`, `G05` | [`PB-08.md`](./PB-08.md) |
| `PB-09` | M4 | Préparer la mise en service | `SKL-10`, `SKL-11` | `G10`, `G06`, `G04` | [`PB-09.md`](./PB-09.md) |
| `PB-10` | M2 | Créer une référence d'architecture | `SKL-05`, `SKL-12` | `G03`, `G11` | [`PB-10.md`](./PB-10.md) |
| `PB-11` | M4 | Analyser et confiner un incident | `SKL-03`, `SKL-10` | `G10`, `H01`, `G06` | [`PB-11.md`](./PB-11.md) |
| `PB-12` | M6 | Conduire une veille et analyser l'impact | `SKL-12` | `G13`, `G11` | [`PB-12.md`](./PB-12.md) |
| `PB-13` | EXT | Instruire une stratégie de portefeuille | `SKL-01`, `SKL-11` | `G09`, `G08`, `G03` | [`PB-13.md`](./PB-13.md) |
| `PB-14` | M6 | Capitaliser et gouverner une leçon | `SKL-12` | `G13`, `G07` | [`PB-14.md`](./PB-14.md) |

> **Neutralité fournisseur (`ADR-003`) :** aucun playbook de ce répertoire n'impose de fournisseur cloud ; tout référentiel fournisseur optionnel vit exclusivement dans `providers/`.
