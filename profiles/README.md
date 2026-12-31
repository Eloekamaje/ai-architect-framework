# Profils d'évaluation et de gouvernance (`profiles/`)

Conformément à [`ADR-003`](../docs/architecture/adr/ADR-003-separation-of-method-provider-profile-and-mandate.md) et à la stratégie de test ([`08-testing-and-agent-evaluation-strategy.md`](../docs/architecture/08-testing-and-agent-evaluation-strategy.md)), les profils constituent l'**Ensemble 3** : ils décrivent les contraintes d'architecture, les règles de classification, les autorités humaines (`L01`–`L28`) et la politique d'exécution/réseau propres à un contexte donné, sans jamais modifier la méthode commune (`framework/`).

> **Règle de sécurité absolue :** ce dépôt public contient **exclusivement des profils synthétiques** sous `profiles/examples/`. Aucun profil réel d'entreprise, aucun nom de personne physique, aucun identifiant interne, aucun secret et aucune donnée réelle ne doivent y être publiés.

---

## 1. Séparation des 3 profils et matrice réseau granulaire (`R01`)

Afin de lever définitivement l'ambiguïté réseau relevée en revue architecturale (**`R01`**), chaque profil distingue explicitement **cinq axes indépendants** d'exécution et de connectivité :

| Axe (`execution_and_network_policy`) | `synthetic-manual` *(ici)* | `synthetic-agentic` *(ici)* | `enterprise-approved` *(hors dépôt public, `MVP-1C`)* |
|---|---|---|---|
| **`network_mode`** *(énumération normative `R06.1`)* | `offline` | `inference_only` (avec `pinned_inference_destinations` explicites par hôte) | Défini par politique privée qualifiée (`L10`) |
| **`local_deterministic_execution`** | `allowed` (hors ligne, zéro LLM) | `allowed` (fichiers locaux synthétiques + futur CLI) | `allowed` (poste durci / CI interne approuvée) |
| **`approved_model_inference_destinations`** | `forbidden` (aucun appel modèle) | `allowed_pinned_only` (`network_mode: inference_only` + `pinned_inference_destinations` non génériques + épinglage hôte/modèle ; `notes` purement informatif) | `allowed_qualified_only` (passerelle/endpoint interne qualifié `L10`/`L18` pour la classe exacte) |
| **`enterprise_system_connectivity`** | `forbidden` | `forbidden` | `governed_per_mandate` (lecture seule qualifiée `L02`/`L07`/`L10` ; jamais implicite) |
| **`web_access`** | `forbidden` | `forbidden` *(aucun accès Web non restreint)* | `forbidden_by_default` (exceptions explicites hors données sensibles) |
| **`arbitrary_external_tool_execution`** | `forbidden` | `forbidden` | `forbidden` (liste blanche d'outils qualifiés `AC15` / `L21` uniquement) |

### Validation statique de configuration vs application sécuritaire à l'exécution (`ADR-006`, `R06`)
Il est impératif de distinguer deux niveaux totalement différents :
1. **Validation statique de configuration (CI `scripts/ci/validate_repo.py`) :** vérifie de manière déterministe la présence des deux profils obligatoires (`synthetic-manual`, `synthetic-agentic`), leur identité, leurs 5 axes réseau/exécution, l'absence de données réelles, l'épinglage modèle/hôte et la cohérence inter-champs. Cette validation empêche l'introduction d'une configuration incohérente ou permissive dans le dépôt, mais **ne constitue pas un contrôle d'exécution**.
2. **Application sécuritaire à l'exécution (Couches C3 / C4 / C5) :** un fichier `profile.yaml` validé par la CI **n'empêche pas physiquement** un assistant IA d'accéder au réseau, au Web ou au disque. Le blocage effectif au moment de l'exécution repose exclusivement sur les permissions d'outils de l'hôte (C3), l'isolement OS / permissions fichiers / pare-feu local (C4) et, en `MVP-1C`, les contrôles d'entreprise IAM/DLP/endpoints (C5).

---

## 2. Vocabulaire normalisé des contraintes (`14D` / `INC-14`)

Chaque capacité ou technologie figurant dans un profil porte l'un des **5 statuts exclusifs** :
1. **`mandatory`** — composant imposé par l'organisation sur ce périmètre (ex. Entra ID / OIDC) ;
2. **`approved`** — composant autorisé dans les conditions de sa fiche ;
3. **`preferred`** — préférence d'orientation (ne lève **jamais** une interdiction ni un statut `unknown`) ;
4. **`unknown`** — statut non établi ou preuve manquante (**suspend** tout usage réel dépendant jusqu'à clarification) ;
5. **`forbidden`** — explicitement interdit sur ce périmètre (écartement immédiat, sauf voie de dérogation `L23` formellement prévue par la règle).

---

## 3. Spécification du futur profil `enterprise-approved` (hors dépôt public · `MVP-1C`)

Le profil **`enterprise-approved`** ne doit **jamais** être stocké dans ce dépôt public. Lorsqu'une organisation prépare un pilote contrôlé (`MVP-1C`), elle crée un **dépôt Git interne privé** (droits restreints, commits signés, revue Sécurité + Architecture) respectant le même contrat de fichiers :

```text
<private-enterprise-profile-repo>/
├── profile.yaml            # Contraintes réelles (5 statuts), classification, destinations qualifiées L10/L15
├── authorities.csv         # Liaisons réelles L01..L28 vers des rôles/instances nommés, suppléants et délais
├── evidence-attestations/  # Références datées (ID, validité [start, end), propriétaire) sans secrets bruts
└── CHANGELOG.md            # Journal des révisions visé par les autorités de domaine
```

### Prérequis obligatoires avant d'activer `enterprise-approved` (`5L` / `19H`)
- **Identité & autorisations (C5) :** liaison effective avec Entra ID / OIDC, ACL Git privées et protection de branches.
- **Destinations & traces (`L10`, `L15`) :** inventaire daté des régions, routes de secours, rétention et politique DLP/masquage pour chaque classe d'information.
- **Validation des délégations (`L01`–`L28`) :** chaque acte `L*` relié à une autorité réelle confirmée avec suppléance (aucun rôle fictif résiduel).
- **Revue réglementaire & risque (`F09`, `19H`) :** confirmation interne de l'applicabilité des directives (ex. BSIF `B-10`, `B-13`, `E-23` édition 2027, vie privée) par les fonctions compétentes — **le framework ne fournit aucun avis juridique ni attestation de conformité**.
- **Acte d'ouverture (`L28`) :** autorisation écrite explicite de pilote délimité (distincte de la production).
