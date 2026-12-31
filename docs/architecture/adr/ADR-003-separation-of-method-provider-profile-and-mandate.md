# ADR-003 · Séparation stricte en quatre périmètres à cycles de vie indépendants

- **Statut :** `Proposed`
- **Date :** 31 décembre 2026
- **Traçabilité conception v0.68 :** Opérationnalise `16G` (`16-03`), `14B`, `14D`, `14G`, `22F` et `23B` ; traite `INC-08` et `INC-14`
- **Autorité requise :** Décideur d'architecture (`L22`) et Responsable méthode (`L27`)

---

## Contexte

Dans les itérations antérieures de l'atelier (`v0.20`–`v0.58`), la méthode, les référentiels AWS, les paramètres d'entreprise, les exercices synthétiques et les simulations de mandats cohabitaient dans une archive cumulative unique. Cette cohabitation crée trois risques graves :
1. Fuite involontaire de données d'entreprise ou de mandats lors de la mise à jour ou du partage de la méthode ;
2. Importation implicite de permissions issues d'un ancien profil (`22F` §5) ;
3. Dérive de versionnement (ex. `16E` figé en `0.60` alors que la conception atteint `0.68`).

## Décision

Imposer une **séparation physique et contractuelle en quatre ensembles indépendants**, chacun doté de son propre manifeste et de son propre cycle SemVer (`MAJOR.MINOR.PATCH`) :

| Ensemble | Emplacement cible | Cycle de vie et autorité | Règle d'isolation |
|---|---|---|---|
| **1. Méthode commune** | `framework/` | SemVer `method_version`, autorité `L27` | Lecture seule à l'exécution ; **zéro** donnée entreprise, **zéro** référence client, **zéro** secret. |
| **2. Contenu fournisseur** | `providers/<vendor>/` (ex. `providers/aws/`) | Daté + SemVer, autorité référent fournisseur | Facultatif ; jamais chargé par défaut ; chaque entrée porte `source_url`, `reviewed_at`, `applies_when`. |
| **3. Profil d'entreprise** | Dépôt privé interne (exemples synthétiques seuls dans `profiles/examples/`) | Versionné par politique interne, autorités métier/données/sécurité | Vocabulaire normalisé à 5 statuts (`mandatory`, `approved`, `preferred`, `unknown`, `forbidden`) ; une préférence ne lève jamais une interdiction. |
| **4. Dossier de mandat** | Dépôt privé dédié par mandat (exemples synthétiques seuls dans `workspaces/examples/`) | Révisions `R1`, `R2`, …, titulaire du mandat (`L01`–`L05`) | Cite explicitement les versions exactes `(method_version, schema_version, profile_version)` utilisées ; **n'hérite jamais** de permissions par copie. |

Un fichier **`framework/manifest.json`** déclare explicitement les plages compatibles entre `method_version`, `schema_version`, `kernel_version` et `adapter_version`. Un dossier de mandat référence ces versions dans `mandate.yaml` ; en cas d'incompatibilité majeure, le noyau CLI refuse d'écraser le dossier et exige une migration explicite sur copie (`14G`).

## Alternatives envisagées

| Alternative | Avantages | Inconvénients | Motif de rejet |
|---|---|---|---|
| **Monorepo unique mélangeant méthode + profils réels + mandats** | Simple à cloner en une commande. | Risque élevé de divulgation croisée entre mandats et de pollution de la méthode par des règles locales (`14H`). | Inacceptable pour la confidentialité et la sécurité par conception. |
| **Fork de la méthode par équipe ou par mandat** | Autonomie locale immédiate. | Divergence rapide des critères critiques, impossibilité d'appliquer un correctif de gouvernance ou de sécurité global. | Coût de maintenance prohibitif et perte de traçabilité (`L27`). |

## Conséquences

### Positives
- Permet à une banque ou grande entreprise de consommer la méthode open source / interne en lecture seule tout en conservant ses profils et dossiers dans ses dépôts privés soumis à ses ACL.
- Rend les mises à jour de fournisseurs (ex. cycle de vie Bedrock `7F`) totalement découplées de la méthode cœur.
- Élimine la confusion entre le numéro d'archive historique (`v0.68`) et les versions logicielles exécutables (`SemVer`).

### Négatives et mitigations
- *Gestion explicite de la matrice de compatibilité entre versions :* atténuée par `framework/manifest.json` et des tests CI de rétro-compatibilité lisant systématiquement les dossiers `R1`/`R2` des versions antérieures (`21C` §6).

## Conditions de réexamen et réversibilité

- **Réexaminer** si une migration de schéma casse la lecture d'un mandat actif sans chemin de conversion vérifié.
- **Réversibilité :** élevée — les quatre ensembles reposant sur des répertoires et manifestes JSON standards, leur regroupement ou leur redistribution en paquets séparés reste purement organisationnel.
