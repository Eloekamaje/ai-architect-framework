# D08 · Interactions de conception

**D08 · Étude fictive sans résultat mesuré.** A désigne le parcours actuel, B la recherche avec références sans génération et C la synthèse citée. D08 · flux C1 désigne le partage expurgé vers la revue. Ne reprendre de D01 ni les mesures ni les autorisations.

Ces deux vues décrivent des responsabilités. Elles n’imposent aucun composant technique. Les flèches de retour expriment une nouvelle revue du point concerné.

## 1 · L’autorisation de transfert manque

```mermaid
flowchart TD
  A["Demande de synthèse documentaire"] --> B["PB-01 · Confirmer le résultat métier"]
  B --> C["PB-08 · Qualifier titres, extraits et traces"]
  C --> D{"Usage et destination autorisés ?"}
  D -->|Inconnus| E["Demander la preuve au propriétaire"]
  D -->|Interdits| F["Écarter le flux concerné"]
  D -->|Confirmés| G["PB-02 · Étudier les flux admis"]
  E --> H["Poursuivre sur données fictives"]
  E -->|Nouvelle preuve| C
  H --> I["PB-06 · Proposer la comparaison"]
  G --> I
  F --> J["Examiner la recherche admissible"]
  J --> I
  I --> K["PB-07 · Contre-revue"]
  K --> L{"Objection déterminante ?"}
  L -->|Oui| M["Définir la preuve manquante"]
  M --> N["Arbitrage ou report motivé"]
  L -->|Non| O["Soumettre la recommandation"]
```

Le niveau de preuve borne la portée de la décision. Un essai sur données fictives peut être proposé pendant l’instruction d’une autorisation. Il ne vaut pas approbation de données réelles.

## 2 · Deux positions sur la visibilité des titres

```mermaid
sequenceDiagram
    participant A as Architecte
    participant C as Coordinateur
    participant E as Experts ciblés
    participant R as Contre-revue
    participant D as Décideur
    A->>C: Comparer les parcours de consultation
    C->>A: Proposer SEC, DATA et DIST avec motifs
    A->>C: Confirmer le périmètre des avis
    par Avis séparés
        C->>E: Questions et pièces autorisées pour chaque rôle
        E-->>C: Limites et preuves sur le contrôle documentaire
    and Examen indépendant
        C->>R: Question et faits sans les avis initiaux
        R-->>C: Un titre visible peut déjà révéler une information
    end
    C->>A: Distinguer identification, présélection et restitution
    alt Classe des titres inconnue
        A->>D: Proposer un essai fictif et demander la qualification
        D-->>A: Limiter la portée ou ajourner
    else Classe connue et flux admis
        A->>D: Présenter options, risques et conditions de reprise
        D-->>A: Consigner décision, limites et révision
    end
```

Les experts répondent indépendamment, sans exigence de simultanéité. Le propriétaire de l’information confirme la classe. Le décideur reste lié par les autorisations qui relèvent d’autres autorités.
