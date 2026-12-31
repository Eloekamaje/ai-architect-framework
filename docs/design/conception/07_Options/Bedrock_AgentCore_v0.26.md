# Atelier Architecte IA · Amazon Bedrock et AgentCore

> **Laboratoire historique.** Les commandes illustrent une expérience antérieure. La revue 6B se déroule sur dossier, sans exécution.

**5E • v0.26 • 29 décembre 2026 • Qualification locale**

> Mise à jour v0.27 • Appliquer Gouvernance_Bedrock_v0.27.md avant la section 3. Pour le mode connecté, le registre approuvé et les permissions de contrôle sont désormais obligatoires.

## Décision d’architecture

Pour D05, le coordinateur Python détermine le parcours et les deux experts. Bedrock Converse peut rédiger un avis argumenté par expert. La règle de restitution reste déterministe. AgentCore Runtime est la cible d’hébergement. Une équipe qui veut simplement contrôler l’ordre des événements peut utiliser la règle sans appeler de modèle.

Le laboratoire D05 utilise exclusivement trois observations fictives intégrées au programme. D01 à D04 restent réservés au local. Le dossier de travail, les registres et les connexions de l’entreprise restent hors du paquet Runtime.

### Cas de revue

Un registre d’habilitations retire un droit. Une projection alimentée par Kafka reçoit le retrait v17 puis un ancien événement v16. Le délai de propagation observé est de douze secondes. Entra ID authentifie l’utilisateur. Le registre détermine ses droits. La règle impose un retrait effectif avant la prochaine restitution.

| Expertise | Pièces visibles | Question vérifiable |
|---|---|---|
| DATA | REGLE, VERSION | Une ancienne autorisation peut-elle réactiver une copie après retrait ? |
| DIST | REGLE, BUS | Comment interdire une lecture pendant le retard du consommateur ? |

La revue de référence recommande de conserver la version de retrait, de contrôler le droit courant à la restitution et de refuser l’accès si la preuve manque. Kafka peut rester en place. Rejouer les événements hors ordre, suspendre la consommation puis révoquer un droit et tenter une lecture. Exiger zéro restitution non autorisée. Aucune divulgation n’est démontrée par la seule latence. Aucun test réel de Kafka ou d’Entra n’a été exécuté.

## 1 · État des mécanismes

| Composant | Réalisation | Validation restante |
|---|---|---|
| Runtime | GET /ping et POST /invocations, port 8080. Client InvokeAgentRuntime et nouvel identifiant par revue | Image ou paquet approuvé, rôle, point de terminaison, essai signé |
| Bedrock Converse | Deux appels séquentiels maximum par revue. Schéma JSON, limite de 1 200 jetons de sortie par appel, aucun outil | Compatibilité région, modèle, schéma, Guardrails et SDK |
| Guardrails | Identifiant et version numérique obligatoires en mode connecté. Arrêt si la réponse ne se termine pas normalement | Configurer les filtres, tester contenus bloqués et faux positifs |
| IAM | Générateur de politique d’inférence avec condition de version | Examiner les droits effectifs et les politiques de l’organisation |
| Sessions | Aucune conversation persistante dans le code. Une session neuve à chaque invocation du lanceur | Vérifier le lien entre identité, mandat et session dans le service appelant |
| Observabilité | Jetons et durée par expert en réponse. Aucun journal HTTP applicatif de contenu | Configurer CloudWatch, accès, rétention et audit des traces |
| Gateway, Policy, Identity et Memory | Aucun provisionnement. Aucun connecteur d’entreprise | Décision conditionnelle décrite en section 4 |

Les 11 profils et les 14 playbooks restent dans le framework. Le paquet D05 réduit les profils aux questions, méthodes, limites, risques et contrôles nécessaires à DATA et DIST. Les identifiants GENSEC06, GENSUS02, GENREL02 et GENREL06 figurent dans bedrock/profils.json. Les contrôles de la Lens agentique restent à sélectionner si une future variante choisit librement ses actions. Revoir les six piliers et les versions des Lens selon Referentiel_AWS.md. Un appel à un modèle ne prouve aucune conformité.

## 2 · Rejouer sans compte AWS

Depuis une extraction neuve avec Python 3.10 ou supérieur, dans un environnement sans variables D05 préexistantes, lancer les commandes suivantes.

    python3 bedrock_d05.py
    python3 -m unittest test_bedrock
    python3 construire_d05.py ../d05-source
    cd ../d05-source
    D05_MODE=simulation python3 runtime_d05.py

Dans un second terminal, contrôler le contrat HTTP.

    curl -sS http://127.0.0.1:8080/ping
    curl -sS -H 'Content-Type: application/json' -d '{"dossier":"D05","operation":"revue"}' http://127.0.0.1:8080/invocations

Attendre le mode simulation, deux avis, l’état « réserves à instruire » et execution à false. Remplacer D05 par D04 doit produire HTTP 400. Arrêter le processus avec Ctrl+C. Le fichier bedrock/essai.json conserve un exemple. Les durées locales varient et les jetons simulés sont nuls.

Le constructeur vérifie les profils contre le contrat portable puis extrait onze fichiers. Il n’installe aucune dépendance et ne construit aucune image. Le serveur Python fourni sert au laboratoire. Il ne fournit ni authentification locale ni protections de production contre les surcharges.

## 3 · Qualifier dans un compte de laboratoire autorisé

1. Valider la classe synthétique, le fournisseur, le modèle direct en région, la résidence, les politiques de journalisation et le budget. Consigner les références de décision. La validation syntaxique du nom de modèle ne garantit pas la résidence. Les profils interrégionaux sont hors périmètre.
2. Utiliser une version approuvée de boto3 et botocore prenant en charge bedrock-agentcore, Converse avec outputConfig et ignore_configured_endpoint_urls. Figer les versions testées dans la chaîne de livraison. Le SDK AWS est absent du banc local.
3. Définir D05_REGION, D05_MODEL, D05_GUARDRAIL, D05_VERSION et D05_ACCOUNT dans le terminal d’administration. Employer l’identifiant du modèle fondation, l’identifiant court du garde-fou et une version publiée. Depuis la racine du kit, générer le fragment IAM sans appel AWS.

       python3 aws_d05.py politique > ../inference-d05.json

   Le fragment cible la partition commerciale AWS. Le refus explicite de toute autre version s’applique au rôle entier. Utiliser un rôle dédié. Examiner les autres autorisations susceptibles d’élargir le choix des modèles. Compléter séparément la relation de confiance, le rôle d’exécution et le droit d’invocation du client. Ne placer aucun secret dans les fichiers.
4. Préparer un environnement Runtime compatible à partir de la seule extraction d05-source. Inclure les dépendances approuvées. Point d’entrée python3 runtime_d05.py avec D05_RUNTIME=agentcore pour écouter sur toutes les interfaces uniquement dans cet environnement protégé. Garder D05_MODE=simulation lors du premier essai. Limiter les appels entrants au principal de test via IAM. Un Runtime déployé peut coûter de l’argent même en simulation.
5. Depuis le kit complet, définir D05_ARN, D05_REGION et D05_QUALIFIER pour la version approuvée. Après autorisation, utiliser python3 aws_d05.py invoquer. Vérifier le mode reçu. L’appel emploie les identifiants temporaires résolus par le SDK.
6. Après réception du transport, renseigner D05_REGION, D05_MODEL, D05_GUARDRAIL et D05_VERSION dans le Runtime et définir D05_MODE=bedrock. Rejouer sur le point de terminaison qualifié. Conserver un résultat expurgé. Le client affiche les avis. Éviter de rediriger la sortie vers un journal partagé.
7. Tester la mauvaise version de garde-fou, l’absence de permission, le refus du modèle et un autre principal. Exiger un arrêt sans contournement. Pour revenir en arrière, retirer le droit d’invocation, rétablir la version de simulation et retirer les ressources temporaires selon la procédure interne.

Le serveur renvoie un refus générique pour une entrée invalide et suspend la revue sur erreur du fournisseur. Un avis critique arrête le tour. Un avis qui recommande la projection seule entraîne un arbitrage même si les deux experts sont du même avis. Le modèle peut se tromper sur les faits malgré un JSON conforme. L’architecte vérifie les conclusions.

## 4 · Extensions et contrôles de passage

| Besoin | Choix à instruire | Preuve de réception |
|---|---|---|
| Authentification Entra ID | Étudier JWT entrant via AgentCore Identity, émetteur, audience et scopes. D05 utilise IAM pour le client | Jeton expiré et mauvaise audience refusés, cloisonnement de deux utilisateurs |
| Lecture d’un outil local | Gateway et Policy Cedar si les appels transitent par Gateway. Maintenir les contrôles de l’API cible. Aucun accès direct à Kafka depuis le modèle | Action de lecture minimale permise, écriture refusée, aucun chemin alternatif |
| Mémoire | Activer AgentCore Memory seulement après accord sur la finalité, la durée, la suppression et le périmètre | Aucune lecture entre mandats, suppression vérifiée, test de reprise |
| Coût et exploitation | Compter séances, erreurs, latence p95, jetons d’entrée et sortie, contrôles et durée Runtime | Relever les tarifs régionaux datés, inclure Guardrails, logs, réseau et revue humaine. Définir une limite de fréquence en amont |
| Régression | Rejouer D05 lors de chaque changement de modèle, garde-fou ou Lens | Comparer les preuves, le refus des accès, les désaccords et le coût par revue acceptée |

Les plafonds de sortie par appel ne plafonnent pas la dépense globale. Les essais simulés n’estiment ni le coût réel ni la qualité d’un modèle. La configuration CloudWatch et la gestion de l’identité restent à vérifier avant toute donnée d’entreprise.

## Références AWS à maintenir

- [Contrat HTTP AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-http-protocol-contract.html) et [sessions](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-sessions.html)
- [Converse](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html), [sorties structurées](https://docs.aws.amazon.com/bedrock/latest/userguide/structured-output.html) et [Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-use-converse-api.html)
- [Condition IAM GuardrailIdentifier](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-permissions-id.html) et [permissions du Runtime](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-permissions.html)
- [Identity](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-oauth.html), [Policy](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html), [Memory](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory.html) et [Observability](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability.html)
