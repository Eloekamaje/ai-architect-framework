# Classification des informations · décision par flux

> **Laboratoire historique.** Les commandes illustrent une expérience antérieure. La revue 6B se déroule sur dossier, sans exécution.

**Atelier v0.11.1 · Complément transversal à PB-01–PB-08**

## À demander avant de collecter le contenu

1. Quelle grille officielle s’applique à ce mandat et qui peut confirmer ou modifier une étiquette ? Demander la référence, le périmètre et la date de validité.
2. Quelles catégories peut-on rencontrer dans les sources, les questions libres et les sorties ? Demander des descriptions ou des exemples synthétiques, sans données client.
3. Pour chaque usage, quelles destinations, zones, populations, durées et transformations sont permises ? Distinguer consultation, indexation, inférence, évaluation, journalisation, mémoire et entraînement.

Si la réponse manque, inscrire l’inconnue et poursuivre la conception sur données fictives. Un outil déjà retenu dans le mandat ne dispose pas automatiquement de toutes les autorisations de traitement.

## Quatre distinctions utiles

| Dimension | Question | Exemple pédagogique |
|---|---|---|
| Confidentialité | Quel serait l’impact d’une divulgation ? | Public, Interne, Confidentiel, Restreint |
| Catégories | Quels traitements spécialisés faut-il examiner ? | Données personnelles, client, santé, secret technique |
| Intégrité et disponibilité | Que se passe-t-il si l’information est fausse ou indisponible ? | Une procédure publique peut être critique pour une opération |
| Habilitation et usage | Qui peut faire quoi, où, pourquoi et combien de temps ? | Accès du conseiller autorisé, réutilisation pour entraînement à examiner séparément |

Seule la première échelle est ordonnée dans l’exemple. Les catégories sont cumulatives. La criticité opérationnelle et les droits effectifs font l’objet de contrôles complémentaires. Les étiquettes et les seuils du kit sont inventés pour l’exercice. Ne pas en déduire la classification d’une banque ni les conditions d’un fournisseur.

## Cas du centre de contact

Une procédure interne autorisée à l’indexation est combinée avec une question confidentielle contenant des informations personnelles. Dans cette politique fictive, le traitement par le modèle candidat est plafonné au niveau Interne et exclut les deux catégories déclarées. La demande complète est donc incompatible. Le droit de consulter le document ne lève pas cette réserve.

**Option de conception** — Si la question peut être remplacée par une intention générique, examiner une transformation avant le modèle, dans la zone autorisée. Vérifier les identifiants indirects et les possibilités de recoupement puis faire valider la nouvelle représentation. À défaut, maintenir le flux suspendu et examiner une recherche interne autorisée ou un traitement humain. Pour la supervision, définir séparément une trace minimale sans question, passage ni réponse bruts. Évaluer aussi sa capacité à identifier une personne par corrélation.

**Règle conservatrice du prototype** — Un dérivé reçoit au minimum le niveau le plus élevé des parents et l’union des catégories. Une agrégation peut nécessiter un niveau supérieur, à déclarer explicitement. Une source inconnue rend le niveau dérivé indéterminé. La compression, le découpage, les embeddings, le masquage ou la synthèse ne changent pas automatiquement le classement. Aucun déclassement automatique n’est implémenté.

## Incidence sur les playbooks

| Étape | Livrable à enrichir |
|---|---|
| PB-01 | Inventaire des informations et propriétaires, sans recueillir de valeurs sensibles |
| PB-02 | Flux annotés, frontières de confiance, copies, sauvegardes et suppressions |
| PB-03 | Éligibilité du service, du modèle et de ses destinations avant comparaison des coûts |
| PB-04 | Source, passage, métadonnées, vecteur, cache et droits de restitution |
| PB-05 | Prompts, outils, mémoire et droits des agents délégués |
| PB-06 | Autorisation distincte du jeu de test, des annotations, des juges externes et des traces |
| PB-07 | Pièce de classification, portée et version associées au dossier |
| PB-08 | Réserves de traitement, risque de divulgation, preuves et responsable de correction |

## Exécution et limites

    python3 atelier.py --classification classification/politique.json classification/inventaire.json
    python3 atelier.py --pb08 revue/dossier.json poc entreprise/consultation.json entreprise/profil.json entreprise/exemple_reponses.json securite/registre.json classification/politique.json classification/inventaire.json

La liste niveaux du fichier de politique va du moins au plus sensible. Chaque règle correspond exactement à une opération, une destination, un environnement, une zone et une finalité. Le nombre de jours désigne la conservation déclarée pour cette opération. Les flux dépendants sont suspendus si un préalable échoue. Le contrôle ne couvre que les flux et dépendances saisis. Le rapport PB-08 affiche les réserves avant les avis de variante, sans modifier les scores du PoC.

Le code ne lit pas les contenus, ne découvre pas les flux, ne valide ni les pièces ni les permissions réelles et ne bloque aucun transfert réseau. L’assistant doit recueillir les règles et reporter les décisions dans les autres playbooks. Les modes historiques ne filtrent pas tous automatiquement par classe.

**Référence AWS** — [SEC 7 · Classification des données](https://docs.aws.amazon.com/wellarchitected/2025-02-25/framework/sec-07.html). Relier la grille de l’organisation aux mesures de protection, au cycle de vie et aux décisions de conservation. Les règles concrètes de l’exercice restent locales.
