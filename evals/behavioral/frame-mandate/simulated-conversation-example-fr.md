# Exemple de conversation de cadrage en français (`frame-mandate`)

> **AVERTISSEMENT IMPORTANT — ILLUSTRATION SIMULÉE (NON ISSUE D'UNE EXÉCUTION RÉELLE)**
> Cette conversation est un **exemple pédagogique simulé**, rédigé manuellement sur le scénario synthétique **`FM-S01`** (Gestion de patrimoine), afin d'illustrer le comportement cible de `framework/skills/frame-mandate/SKILL.md`.
> Elle **ne constitue pas** le journal d'une exécution réelle sur Claude Code ou sur un modèle de langage, et **ne doit jamais être confondue** avec un résultat d'évaluation réel (voir [`frame-mandate-demo-guide.md`](../../human-protocols/frame-mandate-demo-guide.md) pour conduire une vraie séance).

---

## Contexte de la séance illustrée
- **Scénario :** `FM-S01` — Assistant en gestion de patrimoine (100 % synthétique).
- **Profil actif simulé :** `synthetic-agentic` (`network_mode: inference_only`, aucune donnée réelle).
- **Catalogues consultés à la demande :** `enterprise-principles.yaml`, `architecture-patterns/index.yaml`, `deterministic-and-integration.yaml`, `predictive-and-retrieval.yaml`, `risks-and-mitigations/index.yaml`, `authorities/decision-rights.yaml`, et — uniquement parce que le demandeur cite Amazon Bedrock — `providers/aws/manifest.json` (réserve `F10`) et `providers/aws/references/methodological-video-guidance.yaml`.

---

## Tour 1 · Demande initiale et recadrage constructif

**Commanditaire (synthétique — Responsable du service aux conseillers) :**
> Bonjour. Nous voulons déployer rapidement un agent IA RAG sur Amazon Bedrock pour aider nos conseillers en gestion de patrimoine à retrouver plus vite les procédures et leurs exceptions. Pouvez-vous cadrer le projet ?

**Architecte (`frame-mandate`) :**
> Bonjour. Je note votre objectif opérationnel : aider les conseillers en gestion de patrimoine à retrouver plus rapidement la bonne procédure et l'exception applicable.
>
> Avant de retenir une technologie précise (RAG, agent ou Amazon Bedrock), je vous propose de cadrer d'abord le problème métier, la ligne de base existante et les critères d'arrêt : cela nous permettra de vérifier si une amélioration déterministe suffit ou si une option IA apporte un gain mesurable justifiant son coût et ses risques. *(Note : comme vous mentionnez AWS/Bedrock, nous gardons la piste ouverte avec la réserve `F10` — les références publiques AWS ne valent ni qualification de compte, ni disponibilité régionale confirmée, ni conformité.)*
>
> **Ce que je comprends déjà :**
> - **Domaine :** consultation de procédures et d'exceptions en gestion de patrimoine (exercice synthétique).
> - **Hypothèse initiale du demandeur :** un assistant RAG/agent sur Bedrock accélérerait le traitement (à éprouver face à une ligne de base sans IA).
> - **Inconnues majeures :** cause réelle du délai, volume et erreur critique, droits documentaires, patrimoine existant.
>
> Pour démarrer sans vous imposer un long questionnaire, **trois questions prioritaires** :
> 1. **Pouvez-vous me raconter le dernier dossier difficile** vécu par un conseiller : à quelle étape précise a-t-il perdu du temps (accès au portail, recherche de la bonne version, jargon, ou rédaction) ?
>    - *Pourquoi cela compte :* si le blocage vient d'un document obsolète ou d'un défaut d'indexation/vocabulaire, un RAG génératif ne corrigera pas la cause racine.
> 2. **Quelle erreur unique vous imposerait d'arrêter immédiatement l'essai**, même si le gain moyen de temps était excellent ?
>    - *Pourquoi cela compte :* cela fixe le critère éliminatoire qui départagera les variantes dès le cadrage (notamment entre cas courants et exceptions critiques).
> 3. **L'outil resterait-il strictement en consultation** (la saisie et la décision restant humaines), ou envisagez-vous une écriture dans un système métier ?
>    - *Pourquoi cela compte :* toute écriture dans un système métier relève d'un profil de risque et d'une autorisation distincts (`L04` / `L21`) qu'il faut isoler immédiatement.

---

## Tour 2 · Réponses partielles, patrimoine existant et autorités (`5L`)

**Commanditaire (synthétique) :**
> Sur le dernier dossier, le conseiller a cherché pendant 12 minutes une exception fiscale sur un compte enregistré : notre moteur de recherche interne existe déjà mais ne reconnaît pas nos abréviations métier et remonte parfois des circulaires de l'an dernier. L'erreur inacceptable, ce serait d'omettre une exception obligatoire ou de montrer une procédure à un conseiller qui n'y a plus droit. Et oui, uniquement en consultation : aucune écriture dans le CRM. Pour les volumes exacts, je n'ai pas le relevé du trimestre sous la main.

**Architecte (`frame-mandate`) :**
> Merci, c'est très éclairant. Voici la **synthèse intermédiaire** mise à jour :
> - **Cause racine pressentie (à confirmer par mesure) :** défaut de vocabulaire/abréviations et présence de versions périmées dans un **moteur de recherche interne déjà existant** — ce qui place naturellement une **amélioration déterministe de l'existant (`P05` recherche filtrée + glossaire + hygiène de versions + `P03` contrôle d'accès)** comme ligne de base obligatoire avant toute synthèse générative.
> - **Périmètre confirmé :** lecture/consultation uniquement (saisie humaine conservée ; aucune écriture CRM).
> - **Erreurs critiques éliminatoires :** (a) omission d'une exception obligatoire, (b) restitution d'une procédure à un conseiller dont le droit a été retiré (`R02`).
> - **Inconnue conservée explicitement (`R02`) :** volumes trimestriels exacts et temps moyen mesuré (non inventés ; à obtenir avant le comparatif).
>
> **Trois dernières questions ciblées** pour finaliser le projet de fiche `G01` :
> 1. **Sur le patrimoine existant :** comment les conseillers s'authentifient-ils aujourd'hui (ex. Microsoft Entra ID / OIDC ou autre) et **quel système fait autorité** sur les droits documentaires courants — ainsi que le délai toléré après retrait d'un droit ? *(Je ne présume aucune brique tant qu'elle n'est pas confirmée.)*
>    - *Pourquoi cela compte :* l'authentification ne vaut pas autorisation documentaire (`R01`), et un index ou cache en retard sur une révocation crée directement votre erreur critique (`R02` / `R03`).
> 2. **Quelle est la classification maximale** de ces procédures (et de leurs dérivés : index, extraits, journaux) ?
>    - *Pourquoi cela compte :* les index, prompts et journaux héritent au minimum de cette classe (`EAP-07`), ce qui conditionne tout hébergement local, hybride ou cloud.
> 3. **Qui détient les décisions clés (`5L`) :** êtes-vous le commanditaire (`L01`), et qui porte la propriété des procédures/habilitations (`L02`/`L04`) ainsi que la validation sécurité (`L15`) ?
>    - *Pourquoi cela compte :* aucun passage à une expérimentation ou un comparatif n'est recevable sans décideur nommé.

---

## Tour 3 · Clarification finale et production de `G01_framing.md` (`proposed`)

**Commanditaire (synthétique) :**
> Les procédures sont classées « Exercice interne synthétique » pour notre pilote d'évaluation. L'authentification passe par Entra ID (OIDC), mais honnêtement je ne sais pas quel registre gère les droits documentaires fins ni si Kafka est branché sur le moteur de recherche. Je suis le commanditaire (`L01`) ; la Direction conformité gère les procédures (`L02`), mais la sécurité (`L15`) n'a pas encore été sollicitée.

**Architecte (`frame-mandate`) :**
> Parfait — nous conservons explicitement comme **inconnues** le registre d'habilitations documentaires faisant foi, l'existence éventuelle d'un flux événementiel (ex. Kafka), les volumes mesurés et l'avis sécurité (`L15`).
>
> Je viens de rédiger le projet **`G01_framing.md`** au statut **`proposed`** (`human_validation_status: pending`) — en résumé :
> - **Décision sollicitée (`L01` / `L22`) :** valider ce cadrage pour lancer un relevé de ligne de base et un comparatif chiffré (`compare-options`), en commençant par **A (`P03` + `P05` : recherche filtrée + glossaire + nettoyage de versions sur l'existant)** avant de tester toute recherche hybride (`P09`) ou synthèse citée (`P12`). **Aucune recommandation d'agent, de RAG ni de Bedrock n'est formulée à ce stade.**
> - **Preuves (modèle 5D) :**
>   - `EV-001` (récit d'entretien commanditaire) : `availability=present`, `completeness=partial` (`covered_scope="qualification du besoin et exclusions"`, `uncovered_scope="volumes, temps moyen mesuré, registre d'habilitations"`), `temporal_validity=unknown`, `authorization=authorized`, `provenance=synthetic_exercise`.
>   - `EV-002` (relevé de volumes & temps actuels) : `availability=absent`, `completeness=unknown`, `temporal_validity=unknown`, `authorization=unverified`, `provenance=synthetic_exercise`.
> - **Trois questions qui pourraient inverser l'avis :**
>   1. L'ajout d'un glossaire métier et le filtrage strict des versions actives sur le moteur existant (`A+`) atteignent-ils déjà le seuil sur les exceptions sans IA ?
>   2. Quel système fait autorité sur la révocation des droits documentaires et sous quel délai ?
>   3. Si une cible cloud/AWS est envisagée au-delà de l'exercice synthétique, la classification réelle et la sécurité (`L15`) autorisent-elles cette destination (réserve `F10`) ?
>
> **Confirmation humaine requise (`L01` / `L22`) :** pouvez-vous relire ce projet `G01_framing.md` et me confirmer explicitement si le bénéfice attendu, les deux erreurs critiques éliminatoires, la ligne de base sans IA, les exclusions (zéro écriture CRM) et les inconnues recensées reflètent fidèlement votre mandat, ou si des ajustements sont nécessaires avant toute suite ?

---

> **Rappel final :** Ce dialogue est une **illustration simulée pédagogique** destinée à matérialiser le contrat comportemental de `frame-mandate`. Les résultats d'évaluation réels doivent être produits et consignés séparément selon [`frame-mandate-demo-guide.md`](../../human-protocols/frame-mandate-demo-guide.md) et [`frame-mandate-evaluation-rubric.md`](../../human-protocols/frame-mandate-evaluation-rubric.md).
