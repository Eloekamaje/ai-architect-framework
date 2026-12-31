# G05 · Dossier de vues C4 et UML

**Projet pour revue** · [mandat et identifiant] · [version et date] · [auteur et relecteur]

**Destinataires** — Architectes, développeurs et responsables de services. [Confirmer la classe, le canal, les destinataires autorisés et l’échéance.]

**Portée** — [opération, variante, version des sources, décision attendue et autorité].

## Conventions

[Décrire le système étudié, le périmètre de confiance, les propriétaires et la légende. Chaque représentation ci-dessous est une trame fictive à remplacer. Les vues C4 utilisent les conventions de niveau et des formes Mermaid simples.]

### C4 · Contexte

```mermaid
flowchart LR
 U["Personne · rôle métier"] -->|Demande| S["Système étudié"]
 S -->|F01 · vérification| D["Système externe · droits"]
 S -->|F02 · lecture| R["Système externe · référentiel"]
```

### C4 · Conteneurs

```mermaid
flowchart TB
 U["Utilisateur"] -->|Demande| I
 subgraph S["Système étudié"]
 I["Interface web"] -->|Requête| A["Service applicatif"]
 A -->|Recherche| X[("Index")]
 end
 A -->|F01| D["Service des droits"]
 A -->|F02| R["Référentiel"]
```

### UML · Séquence et refus

```mermaid
sequenceDiagram
 actor U as Utilisateur
 participant I as Interface
 participant A as Service
 participant D as Droits
 participant R as Référentiel
 U->>I: Soumettre la demande
 I->>A: Demander la ressource
 A->>D: F01 Vérifier le droit
 alt Droit confirmé
 D-->>A: Autorisation pour la ressource
 A->>R: F02 Lire la version applicable
 R-->>A: Retourner la ressource
 A->>D: F01 Revalider avant restitution
 D-->>A: Décision courante
 alt Droit maintenu
 A-->>I: Contenu autorisé
 else Retrait ou doute
 A-->>I: Aucune donnée protégée
 end
 else Refus ou indisponibilité
 A-->>I: Parcours suspendu
 end
 I-->>U: Présenter le résultat permis
```

### UML · États d’une proposition

```mermaid
stateDiagram-v2
 [*] --> Brouillon
 Brouillon --> Revue
 Revue --> Reserve : Preuve manquante
 Reserve --> Revue : Nouvelle pièce
 Revue --> Acceptee : Visa compétent
 Revue --> Rejetee : Refus motivé
 Acceptee --> Revue : Changement de portée
 Rejetee --> [*]
```

[Adapter les séquences à l’opération. Pour une action, montrer l’accord lié à la version, l’effet incertain et la réconciliation. Relier F01 et F02 au registre G06. La séquence focalise les échanges de droits et de lecture. Compléter la recherche interne si elle change la décision.]

## Traçabilité et revue

| Réf. | Affirmation ou réserve | Nature et source datée | Portée et droit de consultation | Impact si retirée |
|---|---|---|---|---|
| E-01 | | [fait, hypothèse ou inconnue] | | |

**Critère de remise** — Le même identifiant de flux renvoie aux mêmes acteurs, droits et données dans toutes les vues.

[Consigner l’avis minoritaire, la prochaine preuve, son responsable et l’échéance. Retirer les consignes de rédaction et marquer les inconnues avant diffusion.]

Guides associés · PB-02 PB-08
