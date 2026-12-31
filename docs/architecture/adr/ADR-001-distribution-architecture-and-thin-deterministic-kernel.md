# ADR-001 · Architecture de distribution portable avec noyau CLI déterministe mince

- **Statut :** `Proposed`
- **Date :** 31 décembre 2026
- **Traçabilité conception v0.68 :** Réconcilie `16G` (`16-01`), `21B`, `22F` et `23A`–`23C` ; traite `INC-01` et `INC-02`
- **Autorité requise :** Décideur d'architecture (`L22`)

---

## Contexte

La conception v0.68 comporte une tension structurelle entre deux propositions :
- Les chapitres 16, 20 et 21 préconisent une *application locale modulaire* regroupant coordination, preuves, avis et registre des décisions (`16-01`).
- Les chapitres 22 et 23 préconisent de distribuer d'abord des *compétences Agent Skills* et un dossier de mandat lisible directement, sans moteur ni application (`Option A`).

Or, une distribution purement documentaire (Markdown + prompts) ne garantit pas de manière déterministe les invariants critiques (`TR26`, calculs par segment `AC13`, bornes temporelles `AC20`, contrôle de neutralité `AC05`, refus de destination `AC03`), tandis qu'une application autonome complète (serveur, UI, 19 entités, gestion transactionnelle de capacité) introduirait une complexité prématurée et contreviendrait au principe *« ne pas présumer qu'une application autonome est requise »*.

## Décision

Adopter une architecture en **quatre couches minces** sans application serveur autonome :

1. **Méthode portable (`framework/`)** : compétences au format ouvert Agent Skills (`SKILL.md`), gabarits, playbooks et schémas JSON en lecture seule.
2. **Espace de travail de mandat (`mandate-workspace`)** : fichiers texte structurés versionnés par Git portant l'intégralité de l'état métier.
3. **Noyau CLI déterministe mince (`src/architect_kernel/`)** : exécutable local *stateless*, hors ligne, sans daemon, sans base de données et sans appel LLM, chargé uniquement de valider les schémas, exécuter les calculs exacts, vérifier les règles temporelles/d'accès/de neutralité et opérer la transition atomique `TR26`.
4. **Adaptateurs hôtes minces (`adapters/`)** : exposition non invasive des compétences vers Claude Code et GitHub Copilot CLI, entièrement désinstallables.

L'architecte peut exécuter l'intégralité du parcours **en mode manuel local sans aucun assistant IA** (`K20`), ou en mode assisté via Claude Code / Copilot CLI.

## Alternatives envisagées

| Alternative | Avantages | Inconvénients | Motif de rejet |
|---|---|---|---|
| **A · Option A pure (Markdown seul, sans CLI)** | Coût initial quasi nul, aucune dépendance de code. | Aucune garantie déterministe sur `TR26`, `AC01`, `AC03`, `AC05`, `AC13`, `AC20` ; dépend entièrement de la discipline humaine ou de la conformité stochastique du LLM. | Insuffisant pour les invariants critiques d'entreprise (`I01`–`I12`). |
| **B · Application locale modulaire complète dès Phase 1 (`16-01` littéral)** | Couvre d'emblée les 19 objets, 26 transitions et le grand livre de capacité. | Coût d'ingénierie élevé avant validation d'usage ; sur-ingénierie (réservation de minutes-personnes inutile en Phase 1) ; friction d'adoption face aux outils CLI natifs. | Violation du principe d'incrément minimal et risque de sur-spécification. |
| **C · Microservices / architecture distribuée** | Isolation forte des domaines et montée en charge. | Exploitation disproportionnée pour un poste d'architecte ; viole les contraintes hors ligne et locales. | Rejeté déjà en `16-01` ; non justifié sans besoin prouvé d'isolation réseau. |

## Conséquences

### Positives
- Résout la contradiction entre `16-01` et `23A` sans sacrifier ni la légèreté ni la rigueur déterministe.
- Zéro verrouillage fournisseur : pas de serveur, pas de base propriétaire, pas de SDK LLM dans le noyau.
- Permet un développement strictement **TDD** des invariants dès l'Incrément 1.

### Négatives et mitigations
- *Coût minimal de maintenance d'un outil CLI Python :* atténué par une surface de code volontairement réduite (< 800 lignes pour MVP-0) et quasi zéro dépendance tierce.
- *Le CLI ne remplace pas un moteur d'autorisation SI d'entreprise :* documenté explicitement ; en Phase 1 il vérifie la cohérence déclarative contre le profil local, en attendant l'intégration contrôlée d'autorités externes en Phase 3+.

## Conditions de réexamen et réversibilité

- **Réexaminer vers un service dédié** si une frontière de confiance organisationnelle, un besoin multi-utilisateurs temps réel ou une exigence de disponibilité impose d'isoler la validation sur un serveur interne.
- **Réversibilité :** élevée — tous les artefacts étant des fichiers texte standards (YAML/JSON/CSV/Markdown), le noyau CLI peut être remplacé ou réécrit dans un autre langage sans aucune migration des dossiers de mandats.
