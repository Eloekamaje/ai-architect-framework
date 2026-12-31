# Composer une architecture avec le patrimoine de l’entreprise

**Atelier v0.8.1 · Extension commune aux playbooks · Exemple fictif**

## Décision

Conserver AWS comme premier référentiel de conception cloud. Décrire les capacités de l’entreprise indépendamment du fournisseur. Commencer chaque dossier par une liste explicite de besoins. Le fait qu’un produit figure au catalogue ne crée aucun besoin de l’utiliser. Un service sur site, un SaaS et une plateforme AWS déjà opérée peuvent figurer dans le même profil.

## 1. Séparer le mandat du profil

Le profil recense des options et règles par capacité et périmètre, avec propriétaire, référence, date limite de validité incluse et test à réaliser. Le mandat indique le périmètre, la date de revue et les seules capacités requises. Les termes obligatoire, préféré, disponible et interdit correspondent aux statuts techniques obligatoire, prefere, disponible et interdit.

| Statut dans le profil | Conséquence sur la décision |
|---|---|
| Obligatoire | Inscrire la contrainte dans le schéma et les tests. Si elle est inadaptée, demander un arbitrage documenté avant de retenir une autre option. |
| Préféré | Examiner en premier la capacité partagée. Expliquer le motif d’un écart, par exemple latence, confidentialité ou coût. |
| Disponible | Vérifier l’admissibilité du service au cas d’usage avant de l’évaluer. |
| Interdit | Écarter la solution dans le périmètre concerné. |
| Règle absente, expirée ou contradictoire | Identifier le propriétaire compétent. Suspendre le choix concerné et poursuivre les analyses indépendantes. |

Utiliser une capacité assez précise pour éviter les faux conflits. Par exemple, distinguer identité des employés, identité des clients et identité technique d’une application. Le moteur traite chaque capacité comme un choix unique et signale plusieurs obligations distinctes comme un conflit. S’il faut deux composants complémentaires, les décrire séparément.

## 2. Exemple hybride du centre de contact

Hypothèses pédagogiques exclusivement. Aucune règle interne de la Banque n’a été vérifiée.

| Étape | Réutilisation candidate | Contrôle ou condition de sortie |
|---|---|---|
| Connexion | Microsoft Entra ID, protocole OpenID Connect | Vérifier l’identité dans l’application. Réserver le jeton d’accès destiné à l’API aux appels d’API. |
| Entrée API | Passerelle existante et service métier, par exemple Spring Boot | Confirmer le contrat, la validation du jeton, les permissions et le réseau. Justifier toute deuxième passerelle. |
| Accès documentaire | Service d’habilitations actuel | Filtrer avant exposition au modèle, recontrôler avant restitution et refuser si les droits sont inconnus. |
| Recherche | Moteur du SI à identifier | Demander le catalogue et le propriétaire. Reprendre le banc PB-04 avant d’ajouter un index. |
| Synthèse | Amazon Bedrock si la valeur est démontrée | Vérifier la région, le chemin réseau, les flux autorisés et le traitement des données. Prévoir une identité technique distincte. |
| Maintenance de l’index | Kafka si un flux documentaire est requis et disponible | Tester suppression, doublon, retard et reprise. Pour un faible volume, comparer à une synchronisation planifiée. |
| Exploitation | Datadog si retenu par l’équipe | Corréler les appels par identifiant technique. Vérifier la minimisation des traces et l’absence de texte sensible. |

### Consultation synchrone

Le conseiller se connecte. Le portail appelle l’API avec le jeton d’accès approprié. Le service établit son contexte d’autorisation, récupère uniquement les extraits permis et sollicite la synthèse si elle est utile et autorisée. Le service contrôle les références avant restitution. Un modèle indisponible peut laisser place aux extraits vérifiés. Des droits invérifiables suspendent la restitution.

### Actualisation asynchrone

Le référentiel publie un événement métier après modification. Exemple de contrat fictif, sans contenu documentaire.

    {"eventId":"E-42","documentId":"P1","version":7,"operation":"RETRAIT","schema":1}

Le consommateur vérifie le schéma, gère les doublons et conserve la dernière version appliquée pour chaque document, y compris un marqueur de retrait. Si la version 6 arrive après le retrait 7, elle ne doit pas réactiver P1. Avec une écriture externe dans l’index, prévoir une opération conditionnelle ou idempotente et tester la panne entre mise à jour et confirmation de consommation. Définir un mécanisme de réconciliation avec la source. Le champ version suppose un ordre monotone garanti par le producteur, à vérifier dans le contrat.

**Scénario décisif** — Un accès est révoqué alors que le consommateur Kafka est arrêté. Une nouvelle requête du conseiller doit être refusée par le contrôle d’accès courant, même si le passage se trouve encore dans l’index. Mesurer séparément délai de refus et délai de purge.

## 3. Raccorder le profil aux mandats

| Playbook | Question ajoutée |
|---|---|
| PB-01 | Une capacité en exploitation résout-elle déjà le problème ? |
| PB-02 | Quels composants réutiliser, adapter ou ajouter et qui opère chaque frontière ? |
| PB-03 | La comparaison respecte-t-elle les obligations ? Ajouter intégration, réseau, exploitation, migration et sortie au coût complet. |
| PB-04 | Quelle source fait autorité pour la version et les permissions ? |
| PB-05 | Quelle identité invoque chaque outil et quelles autorisations sont déléguées ? |
| PB-06 à PB-09 | Quelles preuves obtiendra-t-on sur l’environnement cible avant l’expérimentation, la revue et la mise en service ? |
| PB-10 à PB-14 | Quels changements ou incidents doivent déclencher une nouvelle revue de la référence ? |

Tenir séparément les règles obligatoires de l’entreprise et les recommandations des Lens AWS. Consigner tout désaccord dans un ADR avec impact, alternatives, propriétaire et échéance. Un avis favorable sur un benchmark ne lève aucune contrainte d’entreprise.

## 4. Passer du profil fictif au profil réel

Commencer avec une équipe pilote. Inventorier les capacités autorisées à partir du catalogue de services, des standards d’architecture, des contrats API et des registres d’événements. Distinguer présence dans l’inventaire et décision de gouvernance. Faire confirmer l’applicabilité par les propriétaires. Conserver les références de pièces dans un environnement autorisé, sans secrets ni jetons. Pour un déploiement réel, compléter les fiches par classification, zones réseau, environnements, juridictions, niveaux de service, cycle de vie et exceptions approuvées.

Le prototype local lit les fichiers déclarés. Il ne vérifie ni les sources, ni les permissions réelles, ni la connectivité. Il produit un avis par capacité avant le plan de travail. Il ne modifie pas les scores PB-03 et ne bloque aucun déploiement. Le périmètre doit correspondre exactement. Les règles d’héritage entre groupes, filiales et environnements restent à définir.

## Références techniques

- [Microsoft, jetons d’identité et d’accès](https://learn.microsoft.com/azure/active-directory/develop/id-tokens)
- [Apache Kafka, conception et garanties de livraison](https://kafka.apache.org/design/)
- [AWS, validation JWT pour les API HTTP si API Gateway est retenue](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html)
