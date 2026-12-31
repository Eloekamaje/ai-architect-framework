# Catalogue des risques et des solutions d’architecture

**Complément 7B.** Depuis le sommaire de conception, consulter la matrice par option et le guide de décision 7B. Les contrôles proposés restent à démontrer pour chaque variante.

## Registre à compléter par mandat

| Opération et dommage | Prévention | Détection | Réaction | Preuve de clôture | Risque résiduel et autorité |
|---|---|---|---|---|---|
| D01 · R02 et DC01 · titre exposé après retrait, index en retard | Revalider auprès de la source des droits avant exposition | Comparer l’heure du retrait aux décisions et restitutions autorisées à être observées | Suspendre le parcours concerné et examiner les autres consommateurs | Interrompre la projection en simulation, retirer le droit, constater le refus et vérifier un témoin autorisé | Retrait entre contrôle et restitution. Mesure et autorité de décision à confirmer avec le propriétaire du service. |
| Nouveau cas à instruire | À préciser | À préciser | À préciser | À préciser | Responsable, preuve, date et acte éventuel à établir |

Répéter cette analyse pour chaque famille pertinente. Une ligne incomplète demeure ouverte. La profondeur du cas de cohérence ne permet aucune conclusion globale sur la couverture du catalogue.

> **Laboratoire historique.** Les commandes illustrent une expérience antérieure. La revue 6B se déroule sur dossier, sans exécution.

**Atelier v0.13.1 · Extension de PB-08 et PB-10 · Premier domaine approfondi, la cohérence des données**

## Ce que l’architecte doit décider

Quand deux systèmes ne montrent pas la même information, quel résultat peut-on encore fournir sans nuire à l’utilisateur ? Répondre par opération. Un index de recherche peut être mis à jour en différé alors qu’un retrait de droit doit déjà être respecté à la prochaine consultation.

### Questions à poser en premier

1. Quelle source fait autorité pour le contenu, sa version et les droits ? Quelle preuve indique le moment où le changement est effectif ?
2. Une lecture ancienne entraîne-t-elle une gêne, une décision erronée, un effet financier ou une divulgation ? Quel délai métier est acceptable pour chaque opération ?
3. Si la version courante ou les permissions sont invérifiables, faut-il relire la source, attendre, refuser, ou orienter vers une personne habilitée ?

Le délai de fraîcheur et le délai de révocation sont deux décisions distinctes. Recueillir le propriétaire, la portée, le seuil et la preuve. La classification du contenu et la conséquence d’une erreur peuvent imposer une contrainte plus forte que la préférence technologique.

## Fiche détaillée · DC01 et R02

La cohérence à terme, ou *eventual consistency*, admet des lectures temporairement décalées. Si les mises à jour cessent et si la propagation aboutit, les copies convergent. Sans engagement supplémentaire, cette propriété ne donne pas une borne de temps. Une notification perdue sans mécanisme de rattrapage peut maintenir l’écart indéfiniment.

| Opération | Propriété attendue | Option à examiner | Coût ou limite |
|---|---|---|---|
| Lire une actualité interne | Retard borné par un seuil métier | Index asynchrone, mesure du retard et repli hors seuil | La copie reste potentiellement ancienne pendant la fenêtre admise |
| Relire une modification personnelle | Lecture de ses propres écritures | Transmettre la version minimale attendue et attendre ou relire la source | Les changements d’autres sessions peuvent être plus récents |
| Prendre une décision sur un solde | État cohérent au moment de l’opération | Faire valider et exécuter la règle dans le système transactionnel de référence | Une lecture forte isolée ne protège pas une écriture ultérieure contre la concurrence |
| Retirer un accès documentaire | Refus après retrait effectif | Contrôle courant au plus près de la restitution, refus si droits inconnus | Dépendance à l’autorité, frontière entre contrôle et émission à spécifier |

### Exemple du centre de contact

| Instant fictif | Événement | Résultat recherché |
|---|---|---|
| 10 h 00 min 00 s | Retrait effectif des droits dans la source | Le conseiller a perdu son accès |
| 10 h 00 min 02 s | L’index et le cache contiennent encore la procédure | Le contrôle courant refuse la lecture avant transmission au modèle |
| 10 h 00 min 12 s | L’index applique le retrait | Mesurer séparément le délai de convergence de 12 secondes |
| 10 h 00 min 15 s | Un ancien événement est rejoué | La version de retrait reste prioritaire |

**Décision proposée** — Garder l’index asynchrone si sa fraîcheur est acceptable pour le contenu. Évaluer les droits auprès de l’autorité avant exposition au modèle et avant restitution. Si le retrait doit être atomique avec la lecture, étudier une opération unique à la source et définir le traitement des flux en cours. Un contrôle final seul ne récupère pas des données déjà émises. Ne pas promettre une absence absolue de décalage sans préciser la frontière de la garantie.

**Surveillance** — Suivre la version et l’heure de validation à la source, le délai jusqu’à disponibilité dans chaque projection, l’âge de la dernière décision de droits, les écarts de rapprochement et le nombre de restitutions interdites. Le retard du consommateur Kafka seul ne couvre ni l’indexation finale ni les caches. Synchroniser les horloges ou instrumenter la chaîne avec une méthode de mesure adaptée. Si aucun seuil n’est approuvé, signaler l’inconnue.

**Ne pas confondre les remèdes** — Une outbox transactionnelle réduit le risque de perdre l’intention de publication. Le relais peut être retardé ou dupliquer une notification. Un consommateur idempotent évite de répéter un effet mais ne reconstitue pas un événement perdu. L’expiration d’un cache limite sa durée de vie mais ne garantit pas le respect immédiat d’une révocation. Ces mécanismes peuvent être combinés.

### Tests de décision locaux

Le prototype compare les versions d’un même objet pour une lecture stricte, refuse les droits inconnus et simule le rejeu. Pour des états complets, la suite 7 retiré, 7 retiré, 6 actif conserve le retrait 7. Pour des deltas obligatoires, passer de 5 à 7 exige le rattrapage de 6. Les hypothèses sont une version monotone par entité et un même contenu pour une même version. Un conflit de contenu à version identique doit être examiné séparément.

## Mode d’emploi

Dans le kit extrait, lancer les commandes suivantes.

    python3 atelier.py --catalogue
    python3 atelier.py --pb10 . references/evolution.json
    python3 -m unittest test_catalogue

Le premier rapport décrit les risques et les variantes de traitement. Le second ajoute les risques, les solutions candidates et les tests de clôture à chaque mandat documentaire applicable. Les profils sont déclarés dans references/mandats.json pour PB-10 et dans catalogue/contextes.json pour la démonstration autonome. Les identifiants R01 à R11 reprennent le registre PB-08, DC01 à DC05 ajoutent les situations distribuées. Les deux catalogues réutilisent les mêmes fiches de solutions.

**Décision à consigner** — Mandat et opération, référence du risque, impact, vraisemblance à documenter, mécanisme retenu, alternative rejetée, coût, risque résiduel, responsable, test, résultat et condition de réouverture. Une solution proposée ne vaut pas contrôle démontré. Les profils sont fournis par le dossier. Le programme ne découvre pas les composants et ne mesure pas un système distribué réel.

**Sources de conception** — [AWS, garanties de lecture DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html), [AWS, outbox transactionnelle](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html), [AWS, stratégies de cache](https://docs.aws.amazon.com/wellarchitected/latest/framework/perf03-bp05.html). Les choix du cas sont des propositions pour l’exercice.
