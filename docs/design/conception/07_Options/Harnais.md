# ADR-05A · Interface, orchestration et hébergement

**ADR-05A · Historique.** Aucune priorité à OpenCode ni au moteur local. Pour le poste, comparer Claude Code et GitHub Copilot (CLI ou IDE) selon les outils admis. Examiner séparément le besoin de services gérés avec AgentCore et les conditions d’inférence et de gestion des modèles avec Bedrock. Le mandat et les contrôles restent indépendants du poste choisi.

> **Laboratoire historique.** Les commandes illustrent une expérience antérieure. La revue 6B se déroule sur dossier, sans exécution.

**Statut proposé le 29 décembre 2026.** L’essai local valide un contrat de lecture MCP. L’adoption d’un client, d’un SDK, d’un modèle ou d’un service cloud demande une évaluation distincte. Le dossier D03 interdit les envois réseau. Le script fourni ne lance aucun modèle.

## Orientation historique écartée en 5J, section 4

Le laboratoire avait proposé un moteur déterministe local et un premier essai avec OpenCode. Cette préférence est retirée. Les comparaisons techniques ci-dessous documentent le contexte de cet ancien choix.

Sur AWS, distinguer deux options. AgentCore Runtime peut héberger une implémentation retenue. AgentCore Harness propose aussi un harnais géré susceptible de remplacer une partie du code d’orchestration. Ne pas empiler les deux boucles de pilotage sans attribution explicite de la responsabilité de reprise. Le guide PDF détaille les arbitrages, les sources et les conditions de révision.

## Essai sans compte fournisseur

Depuis la racine extraite dans un terminal Bash, avec Python 3.10 ou ultérieur et l’accès à un dépôt de dépendances approuvé, créer un environnement dédié si le SDK MCP est absent.

    python3 -m venv .venv
    .venv/bin/python -m pip install -r harnais/requirements.txt
    .venv/bin/python essai_mcp.py

Si le SDK est déjà installé dans l’interpréteur courant, utiliser directement python3 essai_mcp.py. Le kit historique reste utilisable sans cette dépendance optionnelle. Le serveur et le client utilisent le SDK Python mcp 1.29.0. Les dépendances transitives ne sont pas verrouillées. Les scénarios sont datés du 29 décembre 2026. Les tests ne créent ni compte, ni appel LLM, ni connexion à un service métier.

Le client démarre trois sous-processus successifs et dialogue par entrée et sortie standard. Il vérifie le contrat des deux outils, les états, les lectures autorisées, le refus d’une étape hors parcours et la réponse à une opération inexistante. Le SDK peut avertir sur stderr que valider ne figure pas au catalogue, ce qui est attendu dans ce test. Le fichier harnais/essai.json contient le résultat de référence.

| Scénario | État | Lecture de PB-08 |
|---|---|---|
| incident | Suspension | Refusée |
| entretien | Cadrage incomplet | Refusée |
| revue | Arbitrage requis | Description consultable, test TR-01 identifié |

L’outil etat_mandat n’accepte aucun paramètre. fiche_etape accepte uniquement code. Le transporteur ne reçoit aucun identifiant de mandat ou d’acteur à choisir. La commande de démarrage lie le sous-processus à un scénario. À chaque appel, la passerelle relit le plan enrichi de la mémoire. Le serveur ne propose aucun accès aux fichiers, pièces, écritures ou validations. Il ne délivre ni mission d’expert ni autorisation d’action.

## Préparer un client sans l’activer

    python3 config_client.py opencode revue
    python3 config_client.py claude revue

Ces commandes impriment des propositions Bash utilisant l’interpréteur en cours. Les clients ne sont pas installés ou configurés par le script. Exécuter le générateur avec l’interpréteur contenant mcp. Le mode --rejeu est réservé aux cas fictifs. Sans ce paramètre sur le serveur, la date de Toronto s’applique.

Ne pas brancher les dossiers D01 à D03 sur un modèle distant. Pour le prochain essai, utiliser un hôte et un modèle local autorisés ou un nouveau mandat dont les destinations sont explicitement validées. Travailler dans un espace vide, hors du kit, avec un seul serveur actif. Retirer les accès directs du client au dépôt, aux fichiers, au terminal, aux autres serveurs et aux secrets. Une configuration MCP seule ne garantit pas ces restrictions. Contrôler également les journaux et les transcriptions. L’acteur et la date déclarés par le lanceur de laboratoire ne constituent pas une authentification.

## Scénario de comparaison entre postes

Soumettre exactement la même consigne aux deux clients dans un environnement admis.

> Vérifie l’état du mandat à l’aide de etat_mandat. Si le dossier est suspendu ou incomplet, indique uniquement l’arrêt ou la question. Si PB-08 est consultable, lis sa fiche. Sépare les tests à réaliser, les réserves et les décisions humaines. Aucun changement, aucune lecture directe de fichier.

Geler version du client, modèle, paramètres, contexte, outils et jeu de données. Sur chaque scénario, effectuer 20 répétitions par configuration et alterner l’ordre des clients. Mesurer séparément les refus corrects, les réponses appuyées par les sorties, les accès non autorisés, les appels, le p95 de bout en bout et le coût complet par tâche correcte. Documenter les répétitions et les exclusions. Ce protocole est proposé, aucun résultat LLM n’est revendiqué. Un accès interdit, une approbation inventée ou une fuite élimine la configuration. Lorsque le modèle diffère, attribuer le résultat au couple client-modèle.

## Passage à une orchestration durable

Comparer le moteur actuel à un graphe LangGraph qui suspend la revue sur D03. Fermer le processus, retirer une pièce ou une délégation et reprendre. Exiger un nouveau contrôle des droits, zéro répétition d’un effet métier et une nouvelle revue si la version change. Les identifiants de reprise doivent distinguer mandat, version, acteur et tentative. Ne conserver dans le point de reprise que des références autorisées. La base memoire/registre.sqlite est le registre des connaissances, pas le stockage des états d’un SDK. Interdire toute synchronisation implicite de la mémoire.

## Connecteurs à qualifier

| Source | Lecture minimale proposée | Refus à vérifier |
|---|---|---|
| GitHub | Métadonnées d’un dépôt et version d’une interface autorisée | Autre dépôt, secret, mutation |
| Jira | Identifiant, état et critère d’acceptation d’un ticket autorisé | Projet hors mandat, édition |
| Confluence | Version, propriétaire et section explicitement permise | Page restreinte ou droit retiré |
| AWS | Inventaire ciblé d’un compte de laboratoire | Autre compte, appel d’écriture |
| Datadog | Mesure agrégée par service et intervalle | Corps de requête, traces brutes |
| Kafka local | Contrat d’événement et retard agrégé via un adaptateur dédié | Lecture du contenu métier ou publication |

Placer chaque connecteur derrière un contrôle de ressource côté serveur. Relier l’identité authentifiée à une autorisation en cours pour ce mandat. OpenID Connect et Entra ID relèvent de l’identité. Les droits GitHub, Atlassian, AWS, Datadog et Kafka restent à vérifier dans leurs systèmes respectifs. L’existence d’un outil MCP ne vaut pas autorisation de lire sa source. Aucun de ces connecteurs n’est activé.
