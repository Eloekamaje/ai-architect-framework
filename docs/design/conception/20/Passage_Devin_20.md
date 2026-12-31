# Mandat de démarrage pour Devin · Atelier Architecte IA 0.65

## Message à transmettre avec Atelier_Conception_v0.65.zip

Prépare le premier incrément de l’Atelier Architecte IA. L’objectif est de reprendre localement un mandat d’architecture après fermeture de la session, d’expliquer un changement d’avis et de conserver la décision antérieure. Le produit accompagne l’architecte. Il ne rend pas de décision à sa place. Les cas bancaires servent de jeux d’essai. Ne construis ni portail de gestion de patrimoine ni application de marché.

**Première réponse attendue.** Lis les documents ci-dessous et examine les conventions du dépôt autorisé. Fournis un plan de modification, les composants concernés, la représentation du dossier, le mode de persistance, le traitement des conflits et les tests associés. Signale les contradictions avec les références précises. Aucun changement applicatif pendant cette première étape. Si le dépôt ne fixe pas la pile, proposer un choix motivé et un second choix avec leurs coûts, sans présumer de Python ou de Java.

**Périmètre local.** N’utiliser que des données synthétiques. Aucun accès au SI, secret, connecteur, service de modèle, appel AWS, envoi à un tiers, déploiement ni délégation autonome. Les profils, événements, horloges et rôles sont simulés. L’outil de développement choisi ne devient pas une dépendance du produit.

## Sources à lire dans conception/

1. 16/Specifications_16.md, puis Dictionnaire_16B.csv, Transitions_16C.csv, Interfaces_16D.csv, Configuration_16E.csv et Acceptation_16F.csv. Relever les références I, TR et AC pour chaque lot.
2. 17/Revue_Finale_17.md et Registre_Gel_17.csv pour les réserves. Utiliser Exercice_Reprise_17.zip comme matériel de simulation. Pour une lecture indépendante, l’animateur ne fournit que les pièces d’entrée du tour concerné, sans corrigé.
3. 20/Revue_Conceptuelle_20.md et Plan_Acceptation_20.csv pour la relecture et les lots. Le fichier G09_SIM_12_01_R1.txt est une reconstitution facultative. Exercer aussi son absence. Ne pas l’utiliser comme preuve de signature.
4. 7E/Gabarits pour les livrables, 5L pour les autorités et 15 pour les compétences. Le guide 18 fournit le contexte. Le chapitre 19 explicite les mandats. Si une source diverge de 16 et 17, exposer l’écart avant de modifier la règle.

## Arbitrages à présenter séparément à l’architecte

| Acte proposé | Recommandation de conception | Condition de réexamen |
|---|---|---|
| 16-01 | Application locale modulaire, avec frontières entre coordination, preuves et avis | Besoin démontré d’isolation ou de disponibilité |
| 16-02 | Dossier versionné comme référence de reprise, droits revérifiés | Impossibilité de restituer une réserve admissible |
| 16-03 | Méthode, profil et mandats séparés, compatibilité documentée | Migration rendant un dossier illisible |
| 16-04 | Compétences mobilisées à la demande par un humain | Gain démontré d’une autre organisation sous contraintes identiques |

Ces choix sont recommandés. Pour chacun, conserver l’autorité, la date, le périmètre, le verdict et les réserves. Aucun accord automatique. Traiter aussi la compatibilité du profil 16E et le choix de pile. Attendre le mandat d’implémentation correspondant avant le code.

## Lots proposés une fois les choix rendus

**Lot 1 — Une décision reprenable.** Saisir un mandat fictif, qualifier ses pièces, consigner les options et produire des projets G01, G08, G09 et G10. Fermer et rouvrir le dossier sans conversation. Vérifier à chaque usage les droits, la destination et la validité. Montrer R1, la correction recevable entraînant une seule R2, le conflit concurrent et la variante expirée. Une trace obligatoire indisponible suspend l’opération concernée. Une réponse générique « OK » n’approuve pas plusieurs actes. Préserver la distinction entre avis, décision et remise.

**Démonstration attendue.** Avec les mêmes pièces de départ, montrer successivement le manque de G09, l’avis R1 reconstitué, puis deux copies indépendantes de R1 examinées à 10 h et 13 h. Obtenir 35/40 et 226/240 dans la première, une réserve sans nouvelle conclusion confirmée dans la seconde. Ajouter midi exactement, le retrait du droit et la double soumission. Vérifier que les résultats sont calculés à partir des données en changeant une valeur synthétique. Aucune constante de scénario dans les règles générales.

**Lot 2 — Coordination.** Réserver, rapprocher, annuler et reprendre des travaux manuels. Démontrer les 20 minutes disponibles, les demandes de 15, le solde de 5 puis de 14 après arrêt confirmé. Vérifier le rejeu, la réception tardive et une demande de source supplémentaire.

**Lot 3 — Relève et incidents.** Isoler les retours non admissibles et suivre les dérivés. Utiliser MC-01 comme second exercice. Retrouver +2 % et −1 %, préserver la chronologie et suspendre la diffusion si les droits manquent. Tester la notification tardive sans reproduire d’exposition réelle.

**Sortie de chaque lot.** Remettre un changement révisable séparément, les instructions de lancement local et de test, un tableau cas → résultat observé → preuve → réserve et les questions non tranchées. Ne jamais attribuer un succès à un cas non exécuté. Les contrôles de droits s’appliquent dès la première fonctionnalité concernée, même si un scénario plus complet relève d’un lot suivant. Qualifier l’ensemble local seulement après preuve des 18 cas et contre-revue indépendante. Les quatre extensions sont exclues de ces lots.
