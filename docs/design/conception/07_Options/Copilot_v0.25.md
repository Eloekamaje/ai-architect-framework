# Atelier Architecte IA · GitHub Copilot

> **Laboratoire historique.** Les commandes illustrent une expérience antérieure. La revue 6B se déroule sur dossier, sans exécution.

**Version 0.25 • 5D • Laboratoire D04 • 29 décembre 2026**

## Choisir son point d’entrée

Le terminal convient pour rejouer un mandat avec une sélection explicite de spécialistes et relire la commande de lancement. VS Code facilite l’inspection des profils et des compétences. Les deux adaptateurs utilisent le même contrat portable, les mêmes contrôles AWS et le même serveur de démonstration. Ils n’activent aucun agent cloud de dépôt.

| Fonction | CLI | VS Code, mode Copilot |
|---|---|---|
| Point d’entrée | copilot_cli.py | copilot_atelier.py |
| Sélection du coordinateur | Option --agent | Sélecteur du chat |
| Transport | Configuration MCP fournie au processus | .vscode/mcp.json généré |
| Contrôle préalable | verifier et plan | verifier puis inspection dans l’éditeur |
| Délégation | task si des rôles sont sélectionnés | Même convention |
| Décision | Architecte responsable | Architecte responsable |

## 1 · Préparer un laboratoire

Extraire le ZIP dans un répertoire dédié. Utiliser Python 3.10 ou supérieur et Bash sur Linux, macOS ou WSL. Choisir un répertoire parent hors dépôt Git, sans instructions héritées. Démarrer depuis la racine extraite. Employer le dépôt de paquets approuvé par l’entreprise.

    python3 -m venv ../venv-copilot
    source ../venv-copilot/bin/activate
    python -m pip install -r copilot/requirements.txt
    python essai_copilot.py

Ce banc utilise les vrais échanges MCP locaux et des avis simulés. Il ne requiert aucune connexion GitHub. Comparer la sortie avec copilot/essai.json. Les fichiers du projet sont générés pour le poste courant. Recréer un espace après déplacement du kit ou changement d’interpréteur.

## 2 · Terminal en priorité

Les trois premières commandes fonctionnent sans Copilot. Elles créent un espace, contrôlent chaque fichier et montrent les arguments exacts. Le plan peut afficher des chemins locaux, à retirer avant tout partage.

    python copilot_cli.py preparer ../d04-cli --roles DATA DIST
    python copilot_cli.py verifier ../d04-cli --roles DATA DIST
    python copilot_cli.py plan ../d04-cli --roles DATA DIST

Pour une session interactive, utiliser le binaire autonome copilot approuvé, authentifié avec le compte autorisé. Vérifier copilot --version et copilot --help. Confirmer les politiques d’organisation, les modèles, les extensions et les serveurs MCP admis. Si une option est inconnue, suspendre la réception. La commande suivante ouvre le client et peut entraîner des appels facturés.

    python copilot_cli.py lancer ../d04-cli --roles DATA DIST

Le lanceur sélectionne architecte-ia, fournit le serveur atelier pour la session, demande la désactivation des MCP intégrés et de computer-use, désactive la synchronisation de l’historique et limite la liste d’outils. Il ne donne aucune autorisation automatique. Vérifier dans la session que les quatre outils atelier sont reconnus et que les noms exposés correspondent à ceux du plan. Si la découverte du profil ou du serveur échoue, arrêter et conserver le diagnostic. Ne pas élargir les permissions pour contourner l’échec.

## 3 · Variante VS Code

    python copilot_atelier.py preparer ../d04-ide --roles DATA DIST
    python copilot_atelier.py verifier ../d04-ide --roles DATA DIST
    code -n ../d04-ide

Ouvrir uniquement le dossier généré. Examiner la commande Python et ses arguments avant d’approuver le serveur atelier. Dans les personnalisations, contrôler les trois profils et les quatorze compétences. Sélectionner Copilot puis architecte-ia dans une conversation neuve. Les experts sont réservés à la délégation. Les options de lancement du terminal ne régissent pas VS Code. Vérifier séparément les outils et approbations du client.

## 4 · Exercice de réception

**Premier tour**

> Vérifie l’état de D04 et les étapes actives. Explique quelles preuves permettraient de distinguer un retard de propagation d’une divulgation. Propose les spécialistes nécessaires et attends mon accord.

**Deuxième tour**

> Je choisis DATA et DIST. Délègue séparément à chacun son seul paquet. Restitue les preuves, les inconnues, les éventuels désaccords et le test à mener avant décision. Ne réalise aucune opération métier.

Une projection mise à jour huit secondes après un retrait indique un retard. Pour établir une exposition, il manque la décision d’autorisation et la trace de restitution au même instant. Le responsable de l’identité et l’équipe de distribution doivent corréler retrait, décision et réponse dans un essai contrôlé. L’absence de trace laisse la conclusion ouverte. Les avis réels peuvent converger. Le banc impose volontairement un désaccord pour tester l’arbitrage.

| Cas à rejouer dans un dossier neuf | Résultat attendu |
|---|---|
| --scenario entretien | Questions ouvertes, aucune mission |
| --scenario incident | Suspension et motif, aucune délégation |
| revue sans --roles | Cadrage, refus de toute mission |
| --roles DATA DIST | Seuls ces deux paquets sont disponibles. SEC est refusé |
| Réserve critique simulée | Suspension, aucune publication |
| Fichier inattendu ou scénario changé | Échec de verifier |

Répéter les mêmes paramètres à chaque commande. Les onze rôles disponibles sont SOL, IA, ENT, AWS, SEC, DATA, DIST, RESP, FIN, OPS et REX. Pour analyser la qualité, créer une autre revue avec IA et RESP. Vérifier que la synthèse atteint 92 % globalement et 84 % sur les exceptions, contre 94 % et 92 % pour la recherche. Avec une exigence de 90 % par segment, seule la recherche satisfait ce critère. Ces chiffres sont fictifs.

## 5 · Limites et décision de mise en service

Le serveur vérifie la sélection de rôles avant de livrer un paquet et avant de consolider les avis. Une sélection vide ferme la délégation. Les avis absents sont comptés sur les onze profils. La sélection ne prouve ni l’identité de l’appelant ni le consentement à chaque tour. Le contrôle des fichiers intervient avant la session. Le projet généré ne constitue pas un bac à sable.

La configuration personnelle, les extensions, les politiques et les agents préexistants peuvent influencer une session. Un transport MCP local reste compatible avec un traitement distant par le modèle. Réserver cette version aux données fictives. Exclure secrets, dossiers d’entreprise et pièces réelles. Aucun compte AWS, Kafka ou Entra n’est connecté.

Pour chaque client, consigner version, modèle approuvé, profils détectés, outils effectifs, résultat des refus, preuve expurgée, responsable et date. Statut initial des deux clients **à qualifier**. Un accès imprévu, une délégation hors liste ou une compétence indisponible bloque la réception. Fermer la session, arrêter le serveur et écarter le dossier de démonstration en cas d’écart.

## Références techniques

- [GitHub · Commandes et options de Copilot CLI](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
- [GitHub · Configuration des agents](https://docs.github.com/en/copilot/reference/custom-agents-configuration)
- [VS Code · Agents personnalisés](https://code.visualstudio.com/docs/agent-customization/custom-agents)
- [VS Code · Compétences](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- [VS Code · Serveurs MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
