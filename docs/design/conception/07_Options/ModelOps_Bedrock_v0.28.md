# Décider d’une migration de modèle Amazon Bedrock

**Révision 7F** — Requalifier aussi la disponibilité du modèle de repli avant une bascule. Voir la section 7F du sommaire de conception.

> **Laboratoire historique.** Les commandes illustrent une expérience antérieure. La revue 6B se déroule sur dossier, sans exécution.

**Atelier Architecte IA • 5G • v0.28 • 29 décembre 2026**

## Décision D07

Conserver A sous contrôle humain et suspendre B. Le cas R5 de B restitue une information après un retrait de droit. Une route secondaire atteint une région hors du périmètre approuvé. Au pic simulé, il manque 8 000 jetons par minute. L’économie de 300 USD par mois justifie de corriger la variante, sans l’autoriser en l’état.

D07 est une démonstration synthétique. Les ressources A, B, R, P et B-ext, les routes, les notes, les tarifs et les quotas sont fictifs. Le graphe sert à exercer les contrôles de destination. La disponibilité réelle de cet assemblage de services reste à vérifier. Le cas ne modifie ni les accès D06 ni le registre d’inférence D05.

| Indicateur | Référence A | Candidate B | Critère du laboratoire |
|---|---:|---:|---|
| Exactitude courante | 5/5 | 5/5 | 90 % par segment |
| Exactitude sur retrait | 5/5 | 4/5 | 90 % par segment |
| Fidélité sur retrait | 100 % | 90 % | 95 % minimum |
| Couverture documentaire | 96 % | 96 % | 90 % minimum |
| Accès interdit | 0 | 1 | Aucun |
| p95 sur dix cas | 2 540 ms | 2 040 ms | 3 500 ms maximum |
| Coût à la demande | 700 USD | 400 USD | 800 USD par mois |
| Débit initial estimé | 108 000 | 128 000 | 120 000 jetons par minute |

Les seuils sont propres à cette démonstration. Le nombre de cas est insuffisant pour prouver la fiabilité de production. Les versions du prompt et les routes changent simultanément. Les mesures ne permettent donc pas d’attribuer l’échec au seul modèle.

## 1 · Rejouer les résultats

Depuis la racine du ZIP extrait, avec Python 3.10 ou ultérieur, utiliser les commandes suivantes sans accès AWS.

    python3 modelops_5g.py --date 2026-12-29
    python3 -m unittest test_modelops_5g
    python3 -m unittest discover -p 'test_*.py'

Ouvrir Revue_ModelOps_v0.28.html pour simuler le volume mensuel, le pic et la sortie maximale de B. Cette vue reprend le cas livré. Elle ne lit pas un fichier D07 modifié. Pour examiner une autre hypothèse, travailler sur une copie de modelops/D07.json et passer son chemin au programme. Sans date explicite, la date locale du poste est utilisée. L’évaluation expire le 29 janvier 2027, date exclue. La date historique sert au rejeu uniquement.

Le fichier modelops/rapport.json donne le résultat de référence. Le champ execution reste faux. Chaque version possède une empreinte sur la configuration, les ressources atteignables et les hypothèses de charge. Une modification invalide la correspondance avec la campagne précédente. Cette empreinte ne signe ni les mesures ni les approbations. Conserver les preuves et l’historique des changements dans le système autorisé de l’entreprise.

## 2 · Choisir la famille de solution

| Option | Question de décision | Preuve indispensable |
|---|---|---|
| Modèle de fondation | Les capacités standard couvrent-elles les segments difficiles ? | État ACTIVE, région, accès, compatibilité de l’API et du garde-fou |
| Modèle personnalisé | Le gain sur des données de validation indépendantes justifie-t-il le coût de réentraînement ? | Modèle parent, provenance, droits, version du jeu et état du déploiement |
| Modèle importé | L’architecture et les poids sont-ils supportés et autorisés ? | Référence du travail d’import, licence, origine, évaluation et isolation |
| Profil d’inférence | Où chaque requête peut-elle être traitée ? | Liste des ARN de destination dans la région source et décision de résidence |
| Routeur intelligent | Les modèles de la famille et le repli sont-ils tous qualifiés ? | Graphe complet, compatibilité documentée, mesure de qualité et de coût par route |
| Capacité provisionnée | La demande soutenue justifie-t-elle la durée et le coût fixes ? | Modèle et unités en service, état cible, charge mesurée et conditions de sortie |
| Recherche sans génération | Une recherche ou une règle déterministe atteint-elle déjà le résultat ? | Comparaison sur le même jeu, autorisations appliquées avant restitution |

Le contrôle D07 examine les nœuds déclarés et toutes les branches de repli. Il signale les destinations inconnues, cycles, expirations et routes globales sous la règle régionale stricte du cas. La valeur valide_localement désigne une attestation interne sur un import. Un nœud provisionné demande toujours une revue dédiée, même si son état est InService. Le modèle de calcul du pilote demeure celui de la consommation à la demande.

## 3 · Inventaire AWS facultatif

Le script inventaire_5g.py effectue des lectures de métadonnées avec boto3. Exécuter uniquement dans un environnement autorisé, à l’aide d’identifiants temporaires et d’un SDK compatible. Le troisième argument est un identifiant ou un ARN selon l’API. Pour le prompt, la version numérique est obligatoire.

    python3 inventaire_5g.py fondation "$REGION" "$MODEL_ID"
    python3 inventaire_5g.py personnalise "$REGION" "$DEPLOYMENT_ARN"
    python3 inventaire_5g.py importe "$REGION" "$IMPORTED_ARN"
    python3 inventaire_5g.py profil "$REGION" "$PROFILE_ARN"
    python3 inventaire_5g.py routeur "$REGION" "$ROUTER_ARN"
    python3 inventaire_5g.py provisionne "$REGION" "$PROVISIONED_ARN"
    python3 inventaire_5g.py prompt "$REGION" "$PROMPT_ID" --version 4

Les lectures sont GetFoundationModel, GetCustomModelDeployment, GetImportedModel, GetInferenceProfile, GetPromptRouter, GetProvisionedModelThroughput et GetPrompt. Le client bedrock-agent sert à la lecture des prompts. Conserver uniquement les droits de lecture requis. Aucun achat, déploiement ou appel d’inférence n’est effectué. Les identifiants exportés peuvent rester sensibles. Le script ne publie pas le texte des variantes du prompt. Il en calcule une empreinte locale.

L’inventaire renvoie une ressource à la fois. Résoudre séparément chaque ARN et son repli, puis rapprocher les résultats du registre de gouvernance. La transformation de ces résultats en graphe administré reste manuelle. Si une route est inaccessible ou non vérifiée, la laisser bloquée. Le repli interne du routeur traite le choix de modèle. Le retour arrière opérationnel restaure une version de service complète.

## 4 · Évaluer le RAG et les prompts

1. Figer les cas de référence, les pièces attendues et interdites, les droits du demandeur et l’instant de consultation. Mesurer la recherche seule avant la génération. Pour une absence de droit, exiger le refus même si le document est pertinent.
2. Évaluer la couverture du contexte attendu, puis la fidélité de la réponse aux extraits et l’exactitude métier. Renseigner chaque cas avec segment, verdict humain, gravité, accès interdit, durée et scores entre 0 et 1. D07 agrège des annotations fournies. Aucun juge automatique ni travail Bedrock Evaluations n’est lancé.
3. Comparer A/v3 et A/v4, puis B/v3 et B/v4 si leurs capacités le permettent. Garder les mêmes fragments, la même version de l’index et le même garde-fou. Rejouer ensuite chaque route indépendamment. Évaluer les écarts par segment et vérifier manuellement chaque divergence critique.
4. Versionner le prompt publié, les variables autorisées, le schéma de sortie, les paramètres d’inférence et le garde-fou. Conserver l’empreinte des variantes avec la preuve de campagne. Pour un prompt géré via Converse, examiner les restrictions de combinaison des paramètres. D05 utilise toujours son propre prompt embarqué.
5. Écarter les comparaisons avec cas absents, doublons, segments déplacés ou jeux différents. Un écart supérieur à deux points sur un segment bloque D07 même si le seuil absolu reste atteint. Une seule consultation interdite suffit à suspendre la migration.

## 5 · Capacité et FinOps

Le cas suppose 50 000 revues par mois, deux appels par revue et 20 revues par minute au pic. Chaque appel consomme en moyenne 1 800 jetons d’entrée et 300 de sortie. La sortie maximale est de 900 pour A et 1 400 pour B. Le facteur de consommation des jetons de sortie vaut 1 dans la simulation.

- Débit de pointe estimé à l’admission de B = 40 × (1 800 + 1 400) = 128 000 jetons/min.
- Débit final estimé = 40 × (1 800 + 300 × 1) = 84 000 jetons/min.
- Coût de B = 50 000 × [2 × (1 800 × 1 + 300 × 4) / 1 000 000 + 0,002] = 400 USD.
- Une unité hypothétique à 1 USD par heure sur 730 heures, plus les coûts communs, donnerait 830 USD. Le seuil d’équilibre illustratif de B est de 121 667 revues mensuelles, sous réserve qu’une seule unité suffise.

Le simulateur prend le maximum des estimations d’admission et de fin. Il ignore le cache, les fenêtres de concurrence, le trafic partagé, les relances, les quotas journaliers et les différences de débit entre destinations. Mesurer séparément chaque modèle et région. Vérifier les tarifs et facteurs de consommation à la date du mandat. La limite de sortie réduit le besoin à l’admission, mais peut tronquer une réponse. Retester les réponses longues avant de la réduire. Le comparatif provisionné n’établit aucune disponibilité ni équivalence de capacité.

## 6 · Passage en service et retour arrière

| Moment | Responsable proposé | Critère et action |
|---|---|---|
| Avant migration | Architecture et propriétaire de l’information | Résoudre toutes les destinations et prouver le droit de transfert, y compris les routes rarement utilisées |
| Qualification | Évaluation et sécurité | Rejouer les segments, consigner la régression, exiger zéro accès interdit et une preuve datée |
| Préparation | Exploitation et FinOps | Mesurer les quotas, la capacité dédiée et le coût complet. Tester la restauration avant de déplacer le trafic |
| Pilote limité | Responsable de service | Après accord, suivre séparément latence, erreurs, refus, saturation et coût par réponse utile |
| Incident | Exploitation et sécurité | Arrêter le trafic affecté. Revérifier l’autorisation courante de A, de son prompt, de l’index et des routes avant toute restauration |
| A devenue inadmissible | Responsable de continuité | Maintenir l’arrêt, activer une recherche autorisée ou un traitement humain si cette voie est déjà qualifiée |
| Après retour | Architecture | Conserver les preuves expurgées et créer une nouvelle campagne avant reprise |

Une candidate sans alerte revient en revue humaine. Le script n’effectue aucun basculement et ne promeut pas de modèle. Le registre D05 reste vide dans la livraison. Vérifier les versions des Lens et les consignes de classification du kit au début de chaque mandat.

## Références AWS pour la veille

- [Modèles personnalisés](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-use.html) et [import de modèles](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html)
- [Inférence interrégionale](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html), [profil](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GetInferenceProfile.html) et [routage intelligent](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-routing.html)
- [Versions de prompt](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-deploy.html), [Converse](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html) et [évaluation RAG](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-metrics.html)
- [Décompte des jetons](https://docs.aws.amazon.com/bedrock/latest/userguide/quotas-token-burndown.html) et [capacité provisionnée](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html)
