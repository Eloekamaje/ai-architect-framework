# ADR-002 · Dossier de mandat versionné par Git comme source unique de vérité

- **Statut :** `Proposed`
- **Date :** 31 décembre 2026
- **Traçabilité conception v0.68 :** Opérationnalise `16G` (`16-02`), `16B`, `16C` (`TR26`), `14F`, `23B` ; traite `INC-03` et `INC-06`
- **Autorité requise :** Décideur d'architecture (`L22`)

---

## Contexte

La reprise d'un mandat d'architecture entre deux sessions, deux architectes ou deux outils (Claude Code ↔ GitHub Copilot CLI) échoue dès que l'état critique réside dans un historique de conversation, un cache local ou un format non normalisé. Par ailleurs, la conception v0.68 laisse deux points ouverts :
1. Aucun schéma physique canonique ne relie les 19 objets de `16B` aux fichiers proposés en `23B`.
2. L'identifiant `G10` désigne à la fois la trajectoire de livraison (`7E/Gabarits/G10_Trajectoire.md`) et la fiche de relève (`13`, `17`, `20`, `23`).

## Décision

1. **Source unique de vérité :** l'état durable de chaque mandat réside exclusivement dans un **répertoire de mandat versionné par Git** (`mandate-workspace`). Aucun historique de conversation, fichier de cache d'assistant ni checkpoint de moteur ne fait foi.
2. **Structure physique normalisée d'un dossier de mandat :**

```text
<mandate-id>/
├── mandate.yaml                 # Identité, titulaire, finalité, classe, pointeur current_revision, state_version
├── revisions.yaml               # Registre immuable des révisions (R1, R2, ...), filiation parente, empreintes SHA-256
├── evidence.csv                 # Inventaire RFC 4180 (UTF-8 sans BOM) des preuves, statuts, validité [start, end)
├── decisions.yaml               # Actes proposés vs statués (L01..L28), autorité, visa daté, portée exacte
├── audit.jsonl                  # Traces minimales expurgées I10 (occurred_at, received_at, zéro texte brut/secret)
├── handover/
│   └── H01_handover.md          # Contrat de relève formel (remplace l'usage ambigu de G10)
├── revisions/
│   ├── R1/                      # Répertoire immuable une fois publié
│   │   ├── G01_framing.md
│   │   ├── G08_comparison.csv
│   │   └── G09_committee_note.md   # Optionnel : absent si non disponible (jamais inventé)
│   └── R2/
│       └── ...
└── proposals/                   # Propositions concurrentes non publiées (conflits TR26 ou G09 reconstitués)
```

3. **Résolution de la collision `G10` :** réserver **`G10`** au gabarit *Feuille de route et conditions de passage* (`7E`) et introduire **`H01`** (`H01_handover.md`) comme contrat canonique de relève, distinguant explicitement les 5 statuts de pièce exigés en `23B` : `present`, `absent`, `expired`, `access_denied`, `reconstructed`.
4. **Normes de sérialisation :**
   - Horodatages : **ISO-8601 avec décalage horaire explicite obligatoire** (ex. `2026-12-30T10:00:00-05:00`) ; toute heure sans fuseau est rejetée par le schéma.
   - Intervalles de validité : objet structuré `{start, end, start_inclusive: true, end_inclusive: false}` (semi-ouvert `[start, end)` par défaut, couvrant exactement la borne de midi d'`EX-17` en `AC20`).
   - Validation : **JSON Schema (Draft 2020-12)** versionné dans `framework/schemas/`.
5. **Concurrence et immuabilité (`TR26`, `AC01`) :** toute publication de révision exige `(expected_parent_revision, expected_state_version)` ; si l'état courant a changé, la publication échoue de façon atomique et la proposition concurrente est conservée sous `proposals/` sans altérer `revisions/R1/` ni `current_revision`.

## Alternatives envisagées

| Alternative | Avantages | Inconvénients | Motif de rejet |
|---|---|---|---|
| **Base SQLite locale par mandat** | Transactions ACID natives, requêtes SQL riches. | Fichier binaire opaque, diffs Git illisibles en PR/revue humaine, couplage fort au schéma binaire. | Nuit à la lisibilité directe par un humain sans outil (`23A`). |
| **Markdown libre seul (sans YAML/JSON Schema)** | Aucune friction d'édition manuelle. | Impossible de valider automatiquement les dates, dénominateurs, statuts de pièces et versions d'état. | Ne satisfait pas `16B` ni la validation déterministe. |
| **Reprise via mémoire/sessions natives de l'assistant** | Zéro gestion manuelle de reprise. | Verrouillage fournisseur, perte totale lors d'un changement Claude Code ↔ Copilot CLI (`AC17`), permissions obsolètes réinjectées. | Contraire à l'invariant fondamental (`16-02`, `K05`). |

## Conséquences

### Positives
- Lisible par un humain avec un simple éditeur de texte, auditable par `git log` / `git diff`, et vérifiable mécaniquement par JSON Schema + CLI.
- Neutralise l'ambiguïté historique autour de `G10` et du `G09` reconstitué (`status: reconstructed`).
- Rend la reprise inter-outils (Claude Code → Copilot CLI → humain) triviale et testable (`AC17`, `K05`).

### Négatives et mitigations
- *Légère discipline de format sur `mandate.yaml` et `evidence.csv` :* atténuée par les gabarits fournis et par la validation instantanée `architect-kernel validate`.
- *Concurrence multi-utilisateurs limitée au modèle Git (pull/merge/CAS local) :* totalement suffisant pour des mandats d'architecture ; un verrouillage distribué serveur ne se justifierait qu'en Phase 4+.

## Conditions de réexamen et réversibilité

- **Réexaminer** si le volume de dérivés/traces d'un mandat dépasse la praticabilité des fichiers texte ou si un contrôle d'accès granulaire au niveau champ en temps réel est exigé par le SI.
- **Réversibilité :** totale — les fichiers YAML/JSON/CSV/Markdown s'exportent trivialement vers n'importe quelle base de données ou plateforme documentaire future.
