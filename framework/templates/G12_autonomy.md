---
template_id: "G12"
template_version: "1.0.0"
status: "proposed"
human_decision_status: "pending"
mandate_id: ""
lot_id: ""
revision_id: "R1"
author_role: ""
created_at_iso8601_tz: ""
design_ref: "docs/design/conception/7E/Gabarits/G12_Autonomie.md"
required_authority_acts: ["L21", "L16", "L02"]
---

# `G12` · Contrat d'autonomie et bornage d'investigation (`status: proposed`)

> **Condition de remise (`PB-05`, `T04`, `I02`/`I07`) :** un refus d'autorisation, une expiration de preuve et un effet incertain doivent chacun conduire à une conduite explicite. Toute délégation autonome exige un acte **`L21`**.

## 1. Périmètre du lot et justification face à un workflow fixe (`P06`)
- **Question ou investigation bornée (`lot_id`, `request_id`) :**
- **Pourquoi un workflow déterministe fixe (`P06`) ne suffit pas :**
- **Exclusions explicites :**

## 2. Liste blanche des outils, sources et budget indivisible (`I02`, `AC02`, `AC19`)

| Ressource / Outil | Type (`lecture` / `calcul` / `ecriture`) | Autorisation (`L02` / `L21`) | Plafond / Quotas |
|---|---|---|---|
| | | | |

- **Capacité / budget réservé (`L16`, `TR08`/`TR18`) :**
- **Échéance maximale :**
- **Interdiction absolue de lecture anticipée hors périmètre (`AC19`) :** `true`

## 3. Conduites obligatoires sur événements critiques (`TR12`–`TR22`)

| Événement | Conduite obligatoire | Transition `16C` | Autorité d'escalade |
|---|---|---|---|
| Refus ou révocation d'accès (`AC03`, `AC08`) | Arrêt immédiat, zéro restitution protégée | `TR12` | `L02` / `L07` |
| Expiration de preuve (`AC20`) | Suspension conclusion, demande attestation | `TR12` | `L02` / `L01` |
| Effet ou retour incertain (`AC14`, `AC18`, `E13`) | Zéro réémission auto, rapprochement préalable | `TR16` → `TR17` → `TR20` | `L21` / `L16` |
| Source hors périmètre demandée (`AC19`) | Suspension lot, zéro lecture anticipée | `TR12`/`TR16` → `TR17`/`TR20` → `TR13` | `L02` |

## 4. Couches de contrôle effectives (`ADR-006`) et visa `L21`
- **Contrôles C2 (`architect-kernel`), C3 (hôte), C4 (OS/sandbox) et C5 (`MVP-1C`) :**
- **Acte `L21` requis avant exécution :** `pending`
