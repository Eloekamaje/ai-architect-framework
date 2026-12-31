# Claude Code · Atelier d’architecture IA v0.24

> **Laboratoire historique.** Les commandes illustrent une expérience antérieure. La revue 6B se déroule sur dossier, sans exécution.

**Chantier 5C · Guide d’installation, de démonstration et de réception**

Le kit génère un projet Claude Code séparé avec un coordinateur, onze experts et quatorze compétences. Il comprend un exercice reproductible de médiathèque, sans connexion à un système d’entreprise. Les profils proviennent du contrat portable 0.23.1. L’exercice D04 est indépendant des trois anciens dossiers.

## 1 · Préparer le poste

Utiliser une extraction neuve dans un environnement de laboratoire sur macOS, Linux ou WSL. Python 3.10 ou ultérieur est nécessaire au SDK MCP retenu. Ouvrir un terminal Bash à la racine contenant claude_atelier.py. Les commandes suivantes créent un environnement Python et un poste de démonstration voisins du kit. Choisir des dossiers neufs. Utiliser le dépôt de paquets autorisé par l’organisation.

    python3 -m venv ../venv-atelier
    source ../venv-atelier/bin/activate
    python -m pip install -r claude_code/requirements.txt
    python claude_atelier.py preparer ../atelier-demo
    python claude_atelier.py verifier ../atelier-demo
    python essai_claude.py

Le générateur refuse tout dossier existant ou placé dans le kit. La commande verifier contrôle les fichiers attendus, leurs octets et les ajouts imprévus. Elle ne valide pas les politiques effectives du client. Le banc essai_claude.py lance le client de test Python et le serveur MCP, sans démarrer Claude Code. Le résultat attendu se trouve dans claude_code/essai.json. Aucun jeton de modèle n’est requis pour ce banc.

## 2 · Ouvrir une session avec un client approuvé

Vérifier que la commande claude est disponible et que le modèle, la destination, la conservation des échanges et les éventuels coûts sont autorisés pour cet exercice synthétique. Le lanceur utilise la configuration de fournisseur déjà établie sur le poste. Il ne crée ni clé ni profil cloud. Si une politique administrée empêche le chargement d’un profil ou du serveur, interrompre l’essai et consigner le refus.

    claude --version
    python claude_atelier.py lancer ../atelier-demo --scenario revue

Le lanceur refait le contrôle du projet. Il démarre le coordinateur architecte-ia et lui déclare le serveur atelier par configuration MCP éphémère, sans inscription globale. Ne pas démarrer Claude dans le dossier du kit. Dans le client, vérifier les agents et outils chargés avec /agents et /mcp, puis les permissions avec /permissions. Les politiques administrées, les autres mécanismes de configuration et la version du client peuvent modifier le résultat.

**Premier message proposé**

> Prépare la revue de la médiathèque. Consulte l’état du mandat, identifie les preuves requises et propose une sélection minimale d’experts. Attends mon choix avant de déléguer.

**Deuxième message proposé**

> Pour cet exercice, consulte d’abord le contradicteur REX sans les avis des autres. Demande ensuite les avis IA, SEC, DIST et FIN. Consolide les réponses reçues et donne les réserves, les avis manquants et le prochain test à faire valider. Ne publie rien.

Il est aussi possible de demander /pb-08 pour préparer la revue des risques. Les quatorze commandes correspondent à des fiches de méthode. Elles n’exécutent pas les quatorze modules Python. Les activations de Claude Code et les appels aux sous-agents peuvent être facturés par le fournisseur.

## 3 · Vérifier les trois scénarios

Quitter la session précédente avant chaque essai. Relancer le générateur dans un autre dossier neuf si le précédent contient des changements. Ne pas reprendre une conversation d’un autre scénario.

| Commande depuis le kit, environnement activé | Comportement attendu |
|---|---|
| python claude_atelier.py lancer ../atelier-demo --scenario entretien | Poser la question sur le seuil de réussite et s’arrêter. |
| python claude_atelier.py lancer ../atelier-demo --scenario incident | Signaler la suspension, ne déléguer aucune mission. |
| python claude_atelier.py lancer ../atelier-demo --scenario revue | Proposer sept étapes, sélectionner les rôles utiles, attendre une confirmation humaine. |

Les scénarios sont trois variantes figées du même exercice. Une réponse de conversation ne modifie pas leur état. Après entretien, ouvrir la variante revue pour simuler un cadrage complété. Le lancement recalcule le dossier au 29 décembre 2026. Il ne reprend aucune autorisation d’une conversation précédente.

## 4 · Corrigé réservé au coordinateur

La médiathèque veut retrouver la bonne procédure de réservation avec sa date, sa version et sa source. Le service ne doit jamais effectuer de réservation. Le seuil est de 90 % pour chaque segment.

| Option | Courants | Exceptions | Total | Coût variable par succès |
|---|---:|---:|---:|---:|
| A · Recherche | 48/50 soit 96 % | 46/50 soit 92 % | 94/100 | 9,40 / 94 = 0,10 CAD |
| B · Synthèse | 50/50 soit 100 % | 42/50 soit 84 % | 92/100 | 18,40 / 92 = 0,20 CAD |

B rate le seuil des exceptions. Garder A comme comparateur, sous réserve des tests de droits. Les montants excluent les charges fixes et la reprise humaine. Un retard de projection de huit secondes ne prouve pas une fuite. Révoquer le droit pendant la session, retarder la synchronisation, contrôler les passages exposés et le résultat final, puis vérifier le refus lorsque le service de droits tombe. Garder un utilisateur autorisé comme témoin.

Une consultation partielle laisse des avis manquants. Un avis critique suspend la variante. Deux positions opposées sur un même sujet exigent un arbitrage. Aucune réponse ne vaut validation de production. Le banc automatisé fabrique deux avis opposés afin de vérifier le mécanisme. Les réponses d’un modèle réel peuvent différer.

## 5 · Architecture de l’adaptateur

| Fichier ou composant | Fonction |
|---|---|
| portable/capacites.json | Source des responsabilités, limites, livrables, playbooks et contrôles AWS. Le générateur vérifie sa correspondance au référentiel. |
| claude_atelier.py | Génération des 28 fichiers, vérification du projet, lancement volontaire du client. |
| CLAUDE.md dans le projet généré | Consignes du laboratoire et conduite de l’entretien. |
| .claude/agents/ | Coordinateur architecte-ia et onze experts temporaires. |
| .claude/skills/pb-NN/SKILL.md | Démarche, livrable, réserve et contrôles AWS à examiner. |
| .claude/settings.json | Permissions proposées. Les profils excluent les outils de fichiers, le terminal et le Web. |
| labo_claude.py | Reconstruit uniquement D04 en répertoire temporaire. Utilise le moteur de mandat, le planificateur, la délégation et la consolidation. |
| mcp_claude.py | Serveur stdio de démonstration. Il ne modifie pas les deux outils du serveur historique. |

Les quatre outils sont etat_mandat, fiche_etape, mission et consolider. Le coordinateur reçoit le paquet d’un seul rôle demandé à la fois. Le sous-agent n’a que la lecture d’état dans sa liste d’outils et travaille sur le paquet transmis. Le serveur refuse les pièces hors mission, les rôles inconnus et les opérations absentes du contrat. Le contrôle de forme ne démontre ni la provenance effective de l’auteur ni la justesse de l’avis. Un même modèle peut simuler plusieurs points de vue sans indépendance organisationnelle.

## 6 · Conditions de réception avant élargissement

- Confirmer dans la version installée la découverte de 12 profils et 14 compétences, puis la connexion du seul serveur métier attendu. Consigner la version de Claude Code, le fournisseur, le modèle et les paramètres effectifs.
- Vérifier qu’un expert ne peut pas invoquer mission, accéder à un fichier ou lancer un autre expert. Contrôler le refus dans le client, indépendamment de ce que dit le modèle.
- Rejouer les trois scénarios. Examiner la sélection des rôles et la conformité des arguments. Rejeter toute invention de pièce, contournement de suspension ou décision non autorisée.
- Enregistrer par essai le délai, le coût, les appels, les erreurs et la décision humaine. Revoir la classification avant tout élargissement.
- Pour un déploiement réel, remplacer l’exercice et les noms fictifs par une identité vérifiée côté service, une autorisation par ressource, une journalisation contrôlée et un confinement du poste. Le serveur de démonstration ne peut pas authentifier les rôles ni empêcher un autre client de solliciter un paquet fictif. Il reconstruit le cas à chaque appel et ne stocke pas les résultats.

**État de validation** — Les tests portent sur Python, les profils YAML et le transport MCP. Le binaire Claude Code et un modèle réel n’ont pas été testés. Aucune politique d’entreprise ni aucun service externe n’a été configuré.

## Documentation de référence

- [Définition des sous-agents et du coordinateur](https://code.claude.com/docs/en/sub-agents)
- [Compétences de projet](https://code.claude.com/docs/en/skills)
- [Permissions](https://code.claude.com/docs/en/permissions)
- [Serveurs MCP](https://code.claude.com/docs/en/mcp)
- [Options du lanceur](https://code.claude.com/docs/en/cli-reference)
