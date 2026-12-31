# ADR-001 · Architecture de distribution portable avec noyau CLI déterministe mince

- **Statut :** `Proposed` (révisé suite à la revue architecturale PR #1)
- **Date :** 31 décembre 2026
- **Traçabilité conception v0.68 :** Réconcilie `16G` (`16-01`), `21B`, `22F` et `23A`–`23C` ; traite `INC-01` et `INC-02`
- **Autorité requise :** Décideur d'architecture (`L22`)

---

## Contexte

La conception v0.68 comporte une tension structurelle entre deux propositions :
- Les chapitres 16, 20 et 21 préconisent une *application locale modulaire* regroupant coordination, preuves, avis et registre des décisions (`16-01`).
- Les chapitres 22 et 23 préconisent de distribuer d'abord des *compétences Agent Skills* et un dossier de mandat lisible directement, sans moteur ni application (`Option A`).

Or, une distribution purement documentaire (Markdown + prompts) permet de valider rapidement la **valeur d'expertise architecturale**, mais **ne peut pas garantir de façon déterministe** les invariants critiques (`TR26`, calculs par segment `AC13`, bornes temporelles `AC20`, liste blanche de neutralité `AC05`, refus de destination `AC03`). Inversement, construire d'emblée une application autonome complète retarderait la validation de la valeur métier et introduirait une complexité prématurée.

## Décision

Adopter une architecture en **quatre couches minces** sans application serveur autonome, **déployée en paliers progressifs** (`MVP-0A` → `MVP-0B` → `MVP-0C` → `MVP-1`) afin de valider l'expertise architecturale au plus tôt sans jamais revendiquer de garantie technique avant son implémentation et son test :

1. **Méthode portable (`framework/`) — livrée dès `MVP-0A` :** compétences au format ouvert Agent Skills (`SKILL.md`), gabarits canoniques (`G01`, `G08`, `G09`, `H01`), catalogues d'architecture (`7A`, `7B`, `7D`, `5L`), module fournisseur optionnel (`providers/aws/`) et schémas JSON en lecture seule.
2. **Espace de travail de mandat (`mandate-workspace`) — structuré en `MVP-0A`, durci transactionnellement en `MVP-0B` :** fichiers texte versionnés par Git avec instantanés de révision immuables et pointeur de publication atomique `HEAD.json` (`ADR-002`).
3. **Noyau CLI déterministe mince (`src/architect_kernel/`) — livré en `MVP-0B` :** exécutable local *stateless*, hors ligne, sans daemon, sans base de données et sans appel LLM, exposé derrière un **contrat CLI stable indépendant du langage** (`ADR-007`).
4. **Adaptateurs hôtes minces (`adapters/`) — qualifiés en `MVP-0C` :** exposition non invasive des compétences vers Claude Code et GitHub Copilot CLI, entièrement désinstallables sans perte du dossier.

L'architecte peut exécuter l'intégralité du parcours **en mode manuel local sans aucun assistant IA** (`K20`).

### Précision de frontière de sécurité
Le noyau CLI fournit une **validation applicative déterministe** lorsqu'il est invoqué (par l'architecte, un skill ou la CI) ; il **n'empêche pas physiquement** un assistant IA disposant d'outils fichiers directs de lire ou modifier des fichiers sur disque (`ADR-006`, `09-security-and-governance-strategy.md`). L'isolement physique repose sur les permissions OS/système de fichiers et, à terme, sur les contrôles d'autorisation d'entreprise.

## Alternatives envisagées

| Alternative | Avantages | Inconvénients | Motif de rejet |
|---|---|---|---|
| **A · Option A pure durablement (Markdown seul, sans CLI)** | Coût initial quasi nul, aucune dépendance de code. | Aucune garantie déterministe sur `TR26`, `AC01`, `AC03`, `AC05`, `AC13`, `AC20` ; dépend entièrement de la conformité stochastique du LLM. | Utile pour démontrer la valeur (`MVP-0A`), insuffisant comme architecture cible (`MVP-0B`). |
| **B · Application locale modulaire complète dès le départ (`16-01` littéral)** | Couvre d'emblée les 19 objets, 26 transitions et le grand livre de capacité. | Retarde la validation de l'expertise architecturale ; sur-ingénierie prématurée. | Contrevient à l'incrément minimal et à la validation rapide de valeur. |
| **C · Microservices / architecture distribuée** | Isolation forte des domaines et montée en charge. | Exploitation disproportionnée pour un poste d'architecte ; viole les contraintes hors ligne et locales. | Rejeté déjà en `16-01` ; non justifié sans besoin prouvé d'isolation réseau. |

## Conséquences

### Positives
- Valide l'expertise architecturale dès `MVP-0A` avant d'investir dans le code, puis durcit les invariants déterministes en `MVP-0B` et la portabilité multi-hôtes en `MVP-0C`.
- Zéro verrouillage fournisseur : pas de serveur, pas de base propriétaire, pas de SDK LLM dans le noyau, contrat CLI réimplémentable (`ADR-007`).

### Négatives et mitigations
- *Absence de garde-fou technique automatisé pendant `MVP-0A` :* compensée par l'interdiction absolue de données réelles (données synthétiques uniquement), l'absence de connecteurs/réseau et une communication explicite qu'aucune garantie technique n'est revendiquée avant `MVP-0B`.
- *Limites de la validation CLI face aux accès directs au système de fichiers :* documentées explicitement dans le modèle en 5 couches de sécurité (`09-security-and-governance-strategy.md`).

## Conditions de réexamen et réversibilité

- **Réexaminer vers un service interne dédié** si une frontière de confiance organisationnelle, une concurrence multi-utilisateurs temps réel ou une exigence d'autorisation centralisée impose d'isoler l'exécution sur un serveur.
- **Réversibilité :** élevée — les artefacts sont des fichiers texte ouverts et l'interface du noyau est un contrat CLI JSON stable (`ADR-007`).
