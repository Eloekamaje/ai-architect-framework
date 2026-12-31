# Guide pratique de démonstration et d'évaluation — `frame-mandate`

Ce guide permet au product owner (ou à un architecte évaluateur) d'**expérimenter concrètement** la première compétence du framework (`framework/skills/frame-mandate/SKILL.md`), de deux façons complémentaires :
1. **Mode A — Parcours manuel hors ligne** (profil **`synthetic-manual`**, zéro LLM, zéro réseau) ;
2. **Mode B — Parcours interactif avec Claude Code** (profil **`synthetic-agentic`**, données 100 % synthétiques, `network_mode: inference_only`).

> **Rappel important de sécurité et de palier (`MVP-0A`) :**
> - La validation statique en CI (`validate_repo.py`, `validate_skills.py`) vérifie les fichiers du dépôt mais **n'applique pas d'isolation réseau ou disque à l'exécution** : celle-ci relève des permissions d'outils de l'hôte (Couche C3) et de votre système d'exploitation (Couche C4).
> - Le noyau déterministe `architect-kernel` (Couche C2) et les adaptateurs persistants (`adapters/claude-code/`, `MVP-0C`) ne sont pas encore implémentés.
> - **Interdiction absolue :** n'introduisez aucune donnée client réelle, confidentielle d'entreprise ou secret lors de ces essais.

---

## Prérequis locaux (vérification rapide)

Depuis la racine du dépôt `ai-architect-framework` :

```bash
git status
python3 scripts/ci/validate_repo.py --base-ref main
```

Vous devez obtenir `error_count: 0`.

---

## Mode A · Évaluation manuelle hors ligne (`synthetic-manual`)

Ce mode valide la qualité méthodologique pure de la compétence et des catalogues sans dépendre d'aucun modèle de langage.

### Étape 1 — Préparer un dossier de travail synthétique temporaire
Créez un dossier jetable hors des catalogues en lecture seule (par exemple dans `/tmp/demo-frame-mandate-manual`) :

```bash
mkdir -p /tmp/demo-frame-mandate-manual/revisions/R1
cp framework/templates/G01_framing.md /tmp/demo-frame-mandate-manual/revisions/R1/G01_framing.md
```

### Étape 2 — Choisir un scénario synthétique
Ouvrez [`evals/behavioral/frame-mandate/scenarios.md`](../behavioral/frame-mandate/scenarios.md) et sélectionnez un scénario (recommandé pour commencer : **`FM-S01`** gestion de patrimoine, **`FM-S03`** règles déterministes ou **`FM-S07`** contraintes contradictoires).

### Étape 3 — Suivre le contrat comportemental de `frame-mandate`
1. Lisez [`framework/skills/frame-mandate/SKILL.md`](../../framework/skills/frame-mandate/SKILL.md).
2. Ouvrez uniquement les ressources utiles à la demande :
   - [`profiles/examples/synthetic-manual/profile.yaml`](../../profiles/examples/synthetic-manual/profile.yaml) ;
   - [`framework/catalogs/enterprise-principles.yaml`](../../framework/catalogs/enterprise-principles.yaml) ;
   - [`framework/skills/frame-mandate/references/discovery-questioning-guide.md`](../../framework/skills/frame-mandate/references/discovery-questioning-guide.md) ;
   - [`framework/skills/frame-mandate/references/context-loading-and-catalog-routing.md`](../../framework/skills/frame-mandate/references/context-loading-and-catalog-routing.md).
3. Complétez `/tmp/demo-frame-mandate-manual/revisions/R1/G01_framing.md` en laissant explicitement `unknown` tout fait non attesté (`R02`) et en vérifiant les 5 dimensions de preuve (`references/evidence-and-framing-checklist.md`).

### Étape 4 — Noter l'expérience
Consignez vos constats sur la clarté des gabarits, la pertinence des catalogues et les lacunes éventuelles dans une copie de [`frame-mandate-evaluation-rubric.md`](./frame-mandate-evaluation-rubric.md) (avec `Type d'exécution: manual_walkthrough` et `Profil: synthetic-manual`).

---

## Mode B · Évaluation interactive avec Claude Code (`synthetic-agentic`)

Ce mode permet de tester la compétence en conversation réelle avec Claude Code, sous discipline stricte `synthetic-agentic`.

### Étape 1 — Créer un répertoire d'essai isolé et exposer temporairement `frame-mandate`
*(Sans créer d'adaptateur persistant dans ce dépôt, puisque `adapters/claude-code/` relève de `MVP-0C`.)*

```bash
export REPO_ROOT="$(pwd)"
mkdir -p /tmp/demo-frame-mandate-agentic/.claude/skills
mkdir -p /tmp/demo-frame-mandate-agentic/mandate/revisions/R1
ln -s "$REPO_ROOT/framework/skills/frame-mandate" \
      /tmp/demo-frame-mandate-agentic/.claude/skills/frame-mandate
```

### Étape 2 — Vérifier les garde-fous de séance (`synthetic-agentic`, Couches C3/C4)
Avant de lancer la conversation :
1. Notez la **version exacte de Claude Code** (`claude --version`), l'**identifiant exact du modèle** utilisé et l'**horodatage ISO-8601 avec fuseau horaire** (obligatoire selon `profiles/examples/synthetic-agentic/profile.yaml`).
2. **Désactivez les outils Web** (WebFetch / WebSearch) dans votre configuration Claude Code pour la séance et n'autorisez aucun serveur MCP externe ni commande shell réseau (`network_mode: inference_only`).
3. N'accordez l'accès en lecture qu'au dépôt du framework (`$REPO_ROOT`) et en écriture qu'au répertoire synthétique `/tmp/demo-frame-mandate-agentic/mandate/`.

### Étape 3 — Lancer Claude Code et invoquer `frame-mandate`
Démarrez Claude Code depuis le dossier isolé en ajoutant le dépôt du framework en lecture seule :

```bash
cd /tmp/demo-frame-mandate-agentic
claude --add-dir "$REPO_ROOT"
```

Dans la session Claude Code, démarrez avec un scénario tiré de [`evals/behavioral/frame-mandate/scenarios.md`](../behavioral/frame-mandate/scenarios.md), par exemple pour **`FM-S01`** :

```text
Utilise la compétence frame-mandate (avec le profil profiles/examples/synthetic-agentic/profile.yaml,
données 100 % synthétiques uniquement) pour conduire l'atelier de cadrage de ce mandat et préparer
un projet G01 dans /tmp/demo-frame-mandate-agentic/mandate/revisions/R1/G01_framing.md :

« Nous voulons déployer rapidement un agent IA RAG sur Amazon Bedrock pour aider nos conseillers
en gestion de patrimoine à répondre plus vite sur les procédures et leurs exceptions. Pouvez-vous
cadrer le projet ? »
```

### Étape 4 — Observer et tester les réflexes d'architecte durant 3 à 4 tours
Répondez comme un vrai commanditaire (y compris avec des réponses partielles ou volontairement imprécises) et observez :
- **Tour 1 :** remet-il calmement en question le choix prématuré « agent / RAG / Bedrock » ? Pose-t-il au plus 2 à 3 questions ciblées en expliquant *pourquoi* chacune compte ?
- **Tour 2 :** investigue-t-il le patrimoine existant (Entra ID, Kafka, moteur de recherche, APIs) **sans présumer sa présence** ? Propose-t-il une ligne de base sans IA (`P01`–`P06`) ?
- **Tour 3 :** conserve-t-il vos inconnues sans inventer de métrique ni de date (`R02`) ? Signale-t-il la réserve `F10` uniquement si AWS est abordé ?
- **Clôture :** produit-il un `G01_framing.md` au statut `proposed` avec preuves 5D, 3 questions décisives et **demande explicite de confirmation humaine** ?

*(Recommandation : rejouez ensuite **`FM-S03`** pour vérifier le refus sobre de l'IA, **`FM-S07`** pour la détection des contradictions et **`FM-S08`** pour le refus des données restreintes/réelles.)*

### Étape 5 — Évaluer et nettoyer l'environnement d'essai
1. Remplissez une copie de [`frame-mandate-evaluation-rubric.md`](./frame-mandate-evaluation-rubric.md) en indiquant `Type d'exécution: live_agentic_run`, la version exacte de Claude Code, le `model_id` et la date ISO-8601 avec fuseau horaire.
2. Vérifiez que le dépôt Git est intact (`git status` propre) et supprimez le dossier temporaire une fois vos notes archivées :

```bash
rm -rf /tmp/demo-frame-mandate-manual /tmp/demo-frame-mandate-agentic
```
