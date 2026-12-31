# Atelier Architecte IA · Accès aux outils et gestion des modèles

**Révision 7F** — Vérifier la date de lancement Bedrock et le régime applicable avant de qualifier le cycle de vie. Voir la section 7F du sommaire de conception.

> **Laboratoire historique.** Les commandes illustrent une expérience antérieure. La revue 6B se déroule sur dossier, sans exécution.

**5F · v0.27 · 29 décembre 2026 · Guide de qualification**

## Décision pour le pilote

Choisir le modèle par mandat et finalité. Autoriser chaque lecture selon l’identité et les droits sur la pièce. Décider séparément si cette pièce peut être envoyée au modèle. Le pilote se limite aux observations fictives embarquées de D05. Il conserve les mandats existants en local. D06 simule une consultation, sans chemin vers D05.

| Question | Autorité | Preuve attendue |
|---|---|---|
| Qui demande la lecture ? | Fournisseur d’identité et Gateway | Jeton vérifié, émetteur, audience, client, portée et validité |
| Peut-on appeler cet outil ? | Politique Cedar de la Gateway | Principal, action, ressource et paramètres autorisés |
| Peut-on lire cette pièce maintenant ? | Service source | Droit courant, classe, finalité et expiration |
| Peut-on transmettre cette information ? | Propriétaire de l’information | Destination autorisée explicitement pour la classe et l’usage |
| Quel modèle peut traiter le mandat ? | Architecture, risque et plateforme | Fiche datée, évaluation, version du garde-fou et contrôles AWS |

## 1 · Exécuter le laboratoire hors ligne

Depuis la racine du ZIP extrait, utiliser Python 3.10 ou ultérieur.

    python3 registre_bedrock.py etat
    python3 comparer_bedrock.py bedrock/campagne_fictive.csv
    python3 acces_d06.py
    python3 bedrock_d05.py
    python3 -m unittest test_gouvernance_aws test_bedrock

L’état initial indique une révision 1 sans sélection active. La simulation D05 reste disponible. Les six lectures D06 rendent uniquement un résumé et transfert=false. Les tests utilisent des clients AWS simulés. Aucune de ces commandes ne demande d’identifiants.

## 2 · Comparer avant de promouvoir

Le fichier bedrock/campagne_fictive.csv illustre un format de campagne. Les identifiants, mesures et coûts sont inventés. Chaque ligne décrit une revue complète évaluée par un humain. Chaque configuration doit couvrir les mêmes triplets jeu, segment et cas, une seule fois. Le comparateur rejette un doublon ou un cas absent. La qualité retenue correspond au segment le plus faible. Le p95 utilise le rang supérieur. Le coût moyen utilise les montants fournis.

| Candidat fictif | Courant | Retrait | p95 | USD par revue | Orientation |
|---|---:|---:|---:|---:|---|
| A | 2/2 | 1/2 | 2 000 ms | 0,015 | Suspension pour erreur critique |
| B | 2/2 | 2/2 | 3 000 ms | 0,025 | Revue humaine |

Quatre cas par configuration illustrent la décision sans établir une qualification statistique. En entreprise, figer les prompts, les paramètres, les versions des outils, les pièces, la définition des erreurs critiques et les seuils avant les essais. Inclure les cas rares, les refus injustifiés et les changements de droits. Répéter les essais et documenter les écarts. Inclure inférence, filtres, Runtime et exploitation dans le périmètre de coût retenu. Le plafond du registre porte sur un coût évalué. Il ne limite pas le cumul des appels.

## 3 · Administrer le catalogue Bedrock

| Étape | Action et responsable | Condition de sortie |
|---|---|---|
| Découvrir | Plateforme, inventaire régional AWS | Identifiant exact, fournisseur, cycle et mode d’inférence |
| Candidater | Architecte, copie de bedrock/candidat.json dans une branche de revue | Jeu et périmètre documentés, état candidat |
| Évaluer | Équipe indépendante, banc isolé autorisé | Preuve de compatibilité Converse, JSON structuré, Guardrails et résidence, résultats par segment |
| Approuver | Responsable du mandat et gouvernance | Référence de décision, propriétaire, preuve, échéance et zéro erreur critique |
| Publier | Plateforme, révision suivante de bedrock/registre.json | Une clé active, fiche approuvée, permissions et configuration concordantes |
| Suspendre | Exploitation, retrait de l’accès puis diffusion du registre | État suspendu, sélection active nulle et nouvelle version du Runtime |
| Remplacer | Architecture et plateforme | Nouvelle évaluation, tests de non-régression, révision distincte et retour arrière vérifié |

**Le registre est une configuration administrée.** Restreindre les écritures et imposer une revue du changement en dehors du modèle. Le code vérifie les champs et seuils déclarés. Il ne vérifie ni la signature de la décision ni la véracité des preuves externes. Chaque changement de modèle, version de filtre, région ou jeu requiert une nouvelle fiche. Les identifiants de preuve doivent être opaques et exempts d’information confidentielle.

Pour une nouvelle révision, copier la structure du candidat et renseigner les valeurs réelles approuvées. La clé actif doit désigner une fiche dont etat vaut approuve. Utiliser des dates ISO en UTC, expiration exclusive. Renseigner qualite et seuil entre 0 et 1, la latence et sa limite en millisecondes, le coût et son plafond en USD. Une fiche suspendue, expirée ou incomplète bloque le mode connecté. Le registre livré est volontairement vide. Le candidat de démonstration ne doit jamais être promu.

### Commandes de qualification AWS

Ces commandes concernent exclusivement un compte de laboratoire autorisé, le SDK boto3 compatible et des identifiants temporaires. Elles lisent des métadonnées ou génèrent une politique. Aucune n’accepte d’accord commercial ni ne souscrit à un modèle.

    python3 registre_bedrock.py inventaire
    python3 registre_bedrock.py qualifier
    python3 aws_d05.py controles > ../lectures-d05.json
    python3 aws_d05.py politique > ../inference-d05.json
    python3 construire_d05.py ../d05-source-v027

- Inventaire utilise D05_REGION et bedrock:ListFoundationModels. Séparer ce privilège d’inventaire du rôle Runtime.
- Qualification et Runtime utilisent D05_REGION, D05_MODEL, D05_GUARDRAIL et D05_VERSION. Les deux générateurs IAM exigent aussi D05_ACCOUNT. Examiner les fragments avec le propriétaire IAM. GetFoundationModelAvailability utilise la ressource générique avec condition régionale. Les lectures du modèle et du garde-fou ciblent leurs ARN.
- Le paquet Runtime de onze fichiers contient une copie du registre. Le reconstruire puis redéployer pour tout changement. En urgence, révoquer les permissions ou fermer le point de terminaison. Modifier un ZIP local ne révoque aucun processus distant.
- Reprendre la section 3 du guide 5E pour le transport et l’appel. Utiliser un dossier de sortie neuf. Conserver l’ancien point de terminaison uniquement si sa qualification reste valide.

### Contrôles à chaque revue connectée

Le serveur sélectionne une seule fiche pour DATA et DIST. Il vérifie le statut interne puis interroge GetFoundationModel, GetFoundationModelAvailability et GetGuardrail avant le premier appel Converse. Seuls les modèles fondation directs, régionaux, texte et à la demande sont admis par ce pilote. L’état AWS doit être ACTIVE. Le fournisseur et l’ARN doivent correspondre. Un accord en attente, une indisponibilité, une erreur d’API ou un garde-fou non prêt suspendent la revue. Une qualification réussie ne garantit pas la capacité disponible au moment de l’inférence.

La réponse réussie contient la révision, la fiche, le modèle, la région, la version du garde-fou et la référence de preuve. Pas de substitution automatique. Les profils interrégionaux, modèles personnalisés ou importés, routage intelligent et capacité provisionnée exigent une instruction séparée. La règle ACTIVE est un choix conservateur du pilote.

## 4 · AgentCore Identity, Gateway et Policy

D06 simule une identité déjà vérifiée. Le fichier gateway/identite.json décrit un fragment CUSTOM_JWT avec valeurs fictives. Avant une intégration Entra ID, confirmer le tenant, le document de découverte, les claims émis, l’audience de l’API, le client et les portées. Tester notamment la correspondance des claims de client et de portée dans les jetons réels. Le programme local ne valide aucun JWT.

Les six contrats dans gateway/outils.json décrivent chacun une opération lire. Chaque fichier Cedar représente un permis limité à un principal fictif, à la Gateway, à l’action et à une seule pièce. Importer ces règles uniquement après adaptation au schéma réellement généré pour les cibles. Vérifier le refus implicite en l’absence de permis et rechercher les autres politiques qui pourraient accorder des droits plus larges. Le simulateur Python ne compile ni n’exécute Cedar.

| Cible simulée | Objet borné | Risque à tester |
|---|---|---|
| Jira | Critère de réception | Accès à un autre projet |
| Confluence | Principe d’architecture | Page devenue restreinte |
| GitHub | Décision ADR | Lecture d’un autre dépôt ou d’un secret |
| Kafka local | Version du schéma | Lecture du contenu d’un message au lieu des métadonnées |
| Catalogue applicatif | Responsabilité d’une application | Élargissement au portefeuille |
| Référentiel sécurité | Exigence référencée | Export d’une politique sensible |

La classe et les droits sont déterminés côté source. Le demandeur ne peut fournir que mandat et piece. L’essai de révocation relit le registre à la deuxième demande. La classe synthétique est la seule admise. D06 utilise un instant de rejeu fixe au 29 décembre 2026.

Pour la sortie vers un système réel, privilégier une délégation utilisateur bornée si elle est prise en charge par le fournisseur, la cible et le mécanisme d’échange de jetons. À défaut, documenter l’identité de service et imposer un contrôle utilisateur au service cible. Bloquer tout accès direct qui contourne la Gateway. Ne pas utiliser de jeton réel dans les fichiers d’exemple.

## 5 · Réception et preuves

1. Sur une Gateway de test, créer les cibles de lecture, récupérer le schéma et valider chaque politique contre les actions effectives. Vérifier que le moteur est attaché en mode ENFORCE. Le projet ne provisionne aucune cible.
2. Tester une consultation, un autre sujet, un mauvais émetteur, une portée absente, une pièce hors mandat, un retrait entre deux lectures et une tentative d’écriture. Vérifier que le refus intervient avant la remise du contenu.
3. Vérifier séparément le refus de transfert. Ne jamais alimenter les prompts de D05 avec les résumés D06. Une extension à des données réelles devra ajouter un contrôle de destination par flux selon Classification.md.
4. Sur le compte Bedrock de qualification, contrôler le modèle approuvé, le statut Legacy, la région divergente, la version de garde-fou refusée et la panne du plan de contrôle. Ne jamais provoquer le retrait d’un modèle réel pour cet essai. Utiliser des doublures pour les transitions non maîtrisables.
5. Conserver les décisions expurgées, les versions et les résultats par segment. Réexaminer les annonces de retrait et la disponibilité régionale lors de la veille AWS et avant chaque promotion. Aucune tâche planifiée supplémentaire n’est installée par cette livraison.

## Sources primaires AWS

- [Cycle de vie](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html), [inventaire](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_ListFoundationModels.html) et [détails](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GetFoundationModel.html)
- [Disponibilité du modèle](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GetFoundationModelAvailability.html), [garde-fou](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GetGuardrail.html) et [autorisations IAM](https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock.html)
- [Autorisation entrante](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-inbound-auth.html) et [autorisation sortante](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-outbound-auth.html)
- [Schéma Cedar](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-schema-constraints.html) et [mise en service du moteur de politique](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-getting-started.html)
