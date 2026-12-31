# Pack de référence fournisseur AWS (`providers/aws/`) — Optionnel

Ce répertoire constitue le **pack fournisseur AWS optionnel** (Ensemble 2, `ADR-003`). Il est strictement isolé de la méthode commune neutre (`framework/catalogs/`) et n'est **jamais chargé par défaut**.

> **Quand charger ce pack ?** Uniquement lorsque le mandat envisage explicitement AWS (cloud AWS ou hybride avec AWS) parmi les options comparées. Pour un mandat 100 % local, sur site ou sur un autre fournisseur, **ne pas charger `providers/aws/`**.
>
> **Réserve `F10` (active) :** la documentation officielle AWS constitue l'autorité technique publique pour les capacités AWS, mais **ne prouve jamais** la configuration d'un compte d'entreprise, les quotas disponibles, la résidence effective, la conformité réglementaire (ex. BSIF) ni l'admissibilité d'une charge réelle (`L10`, `L13`, `L15`, `L28`).

---

## Navigation par divulgation progressive

Charger uniquement le module correspondant au besoin du mandat :

| Module | Contenu | Quand le charger |
|---|---|---|
| [`manifest.json`](manifest.json) | Versions, URLs officielles vérifiées (`2026-12-31`), réserve `F10`, incertitudes | Systématiquement en premier si AWS est dans le périmètre |
| [`well-architected/framework-and-lenses.yaml`](well-architected/framework-and-lenses.yaml) | AWS Well-Architected (`2026-11-16`), Generative AI Lens (`2025-11-19`), Agentic AI Lens (`2026-06-10`), Responsible AI & ML Lenses, matrice de sélection de périmètre | Cadrage de revue d'architecture AWS (`7C`) |
| [`well-architected/applicability-controls-10c.yaml`](well-architected/applicability-controls-10c.yaml) | 17 contrôles d'applicabilité locale `C10-01`–`C10-17` (`10C`) | Vérification de sécurité, reprise, cloisonnement et limites sur cible AWS |
| [`bedrock/model-selection-and-lifecycle.yaml`](bedrock/model-selection-and-lifecycle.yaml) | Sélection de modèles, politique cycle de vie post-`2026-09-07` vs Legacy, `FoundationModelLifecycle`, fiche de migration | Choix ou migration de modèle sur Amazon Bedrock (`7F`) |
| [`bedrock/rag-and-agentic-architectures.yaml`](bedrock/rag-and-agentic-architectures.yaml) | RAG AWS (Knowledge Bases, OpenSearch, parité ACL Entra ID/Kafka) & Agentique (Step Functions vs Bedrock AgentCore Policy/Gateway/Memory) | Mandats `P09`, `P12`, `P15`, `P16`, `P17`, `P18` sur AWS |
| [`bedrock/security-eval-cost-resilience.yaml`](bedrock/security-eval-cost-resilience.yaml) | Sécurité/Guardrails/Cross-Region (dont réserve Canada `ca-central-1`/`ca-west-1`), éval/CloudWatch, FinOps/Prompt Caching, quotas & résilience | Comparaison `G08`, qualification `L10`/`L13`/`L14`/`L17` |
| [`references/methodological-video-guidance.yaml`](references/methodological-video-guidance.yaml) | 12 repères méthodologiques issus de la vidéo AWS étudiée (Ch. `19` & `22`), **zéro transcription** | Checklist pratique de conception, d'évaluation et de reprise |

---

## Rappel d'architecture d'entreprise (non-exclusivité AWS)

Même lorsqu'AWS est dans le périmètre d'un mandat, les principes [`framework/catalogs/enterprise-principles.yaml`](../../framework/catalogs/enterprise-principles.yaml) restent prioritaires :
- Toujours comparer l'option AWS à une **référence déterministe sans IA (`P01`–`P06`)** et aux capacités locales/hybrides existantes (Entra ID/OIDC, Kafka interne, APIs métier).
- Vérifier avant toute recommandation la **sélection limitée de modèles au Canada** (`ca-central-1`, `ca-west-1`) et les conséquences du routage multi-régions sur la résidence des données (`L10`).
