# Dossier comparatif technique neutre (`compare-options`)

> **Statut : `proposed` — Comparaison factuelle neutre préparée pour contre-revue indépendante (`REX`, `AC05`) et revue humaine (`L01` / `L11` / `L17` / `L22`).**
> Ce document sépare strictement **mesures**, **interprétation factuelle** et **décision**. Il ne formule **aucune recommandation finale** (réservée à `challenge-and-recommend` et à la note `G09`). Toute donnée absente reste `unknown` (`REV-R02`).

```markdown
## 1. Consommation du cadrage `G01` et vérification des préconditions
- **Référence `G01` et version :** `<mandate_id / revision_id / human_validation_status>`
- **Préconditions vérifiées :** `<problème, segments, erreur critique éliminatoire, classification, autorités 5L, exclusions>`
- **Lacunes détectées dans `G01` (et impact sur la comparaison) :** `<aucune, ou liste exacte + statut bloquant/non bloquant>`
- **Contraintes éliminatoires actives :** `<classification/résidence, révocation droits, latence, plafond coût, lecture seule, interdictions profil>`

## 2. Options construites (inclusions et exclusions justifiées)
### 2.1 Options retenues dans la comparaison (nombre adapté au mandat, incluant ligne de base sans IA)
| Variante | Intitulé neutre | Patterns `7A` (`index.yaml`) | Hébergement | Rôle dans la comparaison | Statut d'admissibilité préliminaire |
|---|---|---|---|---|---|
| `A` | `<ligne de base sans IA>` | `<ex. P01 / P02 / P05>` | `<local / hybride>` | Ligne de base sans IA obligatoire | `<admissible / à instruire / écartée>` |
| `B` | `<option distincte>` | `<Pxx>` | `<local / hybride / cloud>` | `<différence structurelle>` | `<admissible / à instruire / écartée>` |

### 2.2 Familles et options explicitement exclues (avec motif factuel)
| Option / Famille écartée | Patterns `7A` | Motif factuel d'exclusion | Condition éventuelle de réexamen |
|---|---|---|---|
| `<ex. Fine-tuning / Agent dynamique / Cloud public>` | `<ex. P14 / P16–P18>` | `<contrainte éliminatoire, sur-complexité, données absentes>` | `<preuve ou décision 5L requise>` |

## 3. Qualification des capacités d'entreprise par option (6 dimensions · `REV-R11`)
| Variante | Capacité d'entreprise | `enterprise_policy_status` | `confirmed_existence` | `mandate_availability` | `usage_authorization` | `technical_suitability` | `supporting_evidence` |
|---|---|---|---|---|---|---|---|
| `A` / `B` | `<Entra ID / Kafka / APIs / Recherche / Cloud>` | `<du profil>` | `<confirmed/absent/unknown>` | `<available/...>` | `<authorized/...>` | `<suitable/...>` | `<EV-xxx ou unknown>` |

## 4. Analyse comparative neutre (11 dimensions `7D` / `7B` / `7F`)
| Dimension | Variante `A` (sans IA) | Variante `B` | Écarts factuels & inconnues conservées (`REV-R02`) |
|---|---|---|---|
| Valeur métier & qualité par segment | | | |
| Sécurité & classification / dérivés (`EAP-07`) | | | |
| Confidentialité & résidence | | | |
| Cohérence éventuelle & fraîcheur | | | |
| Fiabilité, résilience & repli sans IA | | | |
| Performance & latence | | | |
| Coûts complets & coûts unitaires (`M7D-22`) | | | |
| Exploitabilité & observabilité | | | |
| Maintenabilité & complexité (`7F`) | | | |
| Réversibilité & dépendance fournisseur | | | |
| Risques modèles & agents (`EAP-09`) | | | |

*(Si AWS est en périmètre : ajouter la vérification `WA-CORE`/`WA-GENAI`/`WA-AGENTIC`, contrôles `C10-*`, repères vidéo `DCLIByl1H8I` et réserve `F10`.)*

## 5. Risques, mesures d'atténuation, preuves requises et risques résiduels (`7B`)
| Variante | ID Risque (`RSK-*`) | Mesure d'atténuation | Preuve requise | Autorité (`5L`) | Risque résiduel |
|---|---|---|---|---|---|
| `A` / `B` | `<RSK-R01 / RSK-R02 / ...>` | `<contrôle technique ou organisationnel>` | `<test / attestation>` | `<L02 / L15>` | `<faible / modéré / élevé + condition>` |

## 6. Expérimentations nécessaires pour départager les options (`PB-03`, `PB-06`)
| ID Essai | Hypothèse réfutable & variantes comparées | Conditions fixes (corpus, droits, segments, coûts) | Critère d'arrêt / point de bascule | Responsable (`5L`) |
|---|---|---|---|---|
| `EXP-01` | `<hypothèse mesurable>` | `<invariants>` | `<seuil / erreur critique>` | `<L11 / L13 / L15 / L17>` |

## 7. Registre Faits / Hypothèses / Inconnues et Preuves 5D (`ADR-002`)
- **Distinction probatoire :** échecs mesurés vs preuves absentes vs partielles (`AC04`) vs expirées (`AC20`).
- **Lien vers le tableau neutre :** `G08_comparison.csv` (12 colonnes primaires en liste blanche `REX`, zéro colonne `Avis`/`verdict`/`recommendation`).

## 8. Remise neutre (sans recommandation finale)
- **Prochaine étape proposée :** validation humaine des options, hypothèses et essais (`L01` / `L22`), puis contre-revue indépendante `REX` sur le paquet neutre et arbitrage dans `challenge-and-recommend` (`G09`).
```
