# 17 · Revue finale de conception

**Atelier Architecte IA · Base examinée 0.61 · Candidate 0.62 · 30 décembre 2026**

## Avis à l’architecte

**Conserver 0.62 comme candidate de référence. Différer le gel formel.** Le dossier est exploitable pour une revue supervisée sur pièces fictives. Le passage à l’implémentation demande encore une décision distincte. La correction d’une spécification ne prouve pas son fonctionnement.

Trois lectures IA en parallèle, chacune sous deux perspectives, ont été rapprochées des fichiers sources. Le contrôle a porté en priorité sur les chapitres 5M, 7C, 7F, 10, 11 et 13 à 16. Il ne constitue ni une certification, ni une lecture humaine indépendante de chaque pièce. Les arbitrages proposés ici concernent l’Atelier, distinct des solutions qu’il aide à concevoir.

## Six perspectives et arbitrages

| Perspective | Conclusion de revue | Conséquence sur le périmètre |
|---|---|---|
| Entreprise | La séparation méthode, profil et mandat tient. Le profil de test excluait une compétence nécessaire à la comparaison. | Rendre les douze fiches disponibles à la lecture, activer uniquement les gestes justifiés. Les autorisations restent distinctes. |
| IA agentique | Le coordinateur savait suspendre une enquête en prose, sans transition pour une source nouvelle. | Introduire l’arrêt avant lecture, le rapprochement et une nouvelle demande explicite. |
| AWS | Les 126 groupes et les 458 pratiques concordent dans les inventaires internes. Les 17 compléments restent des critères proposés. | Garder le MVP local. Étudier les services selon la charge réelle. La revue n’a pas actualisé les publications AWS. |
| Sécurité et gouvernance | Une heure unique ne permettait pas de distinguer un accès effectué après retrait d’un retrait signalé en retard. | Observer le fait, sa réception et la restitution effective. Une copie non retrouvée laisse le contrôle ouvert. |
| Logiciel | Le changement central R1 vers R2 ne figurait pas dans le cycle du mandat. Une annulation avant départ laissait une ambiguïté sur la réservation. | Ajouter TR26 et préciser la séquence de suspension, solde puis clôture. |
| Architecte utilisateur | La note initiale et la rectification étaient présentes mais la recevabilité de la pièce restait implicite. | Donner au lecteur la portée et l’heure de validité séparément du corrigé. |

## Ce que je retirerais du premier périmètre

Pour le premier parcours, conserver un dossier, un titulaire, une révision courante et les pièces nécessaires à la décision. L’architecte peut jouer les rôles sur papier, sous réserve de confier l’avis indépendant à une autre personne. Différer la mémoire transversale automatisée, les agents permanents, les connecteurs actifs et la sélection dynamique de modèles. Les rôles, compétences et interfaces servent à vérifier les responsabilités. Ils ne justifient pas à eux seuls des services déployés séparément.

## Contre-exemples à rejouer

**Deux corrections arrivent simultanément.** Les deux lecteurs ont ouvert R1. Le premier changement produit R2. Le second ne doit ni écraser R2 ni publier une R2 concurrente. Il doit pouvoir expliquer ce qui reste à rapprocher. La version d’état du mandat change même si son statut reste actif.

**Retrait tardif.** Avec effet à 10 h, restitution à 10 h 02 et réception à 10 h 05, le dossier doit qualifier l’exposition suspectée. Ne pas réécrire l’histoire pour faire croire à un refus à 10 h 02. Conserver l’écart, déclencher PB-11 et signaler les dérivés non localisés.

**Reprise du mandat GP.** Donner au relecteur uniquement les entrées du paquet séparé, dans l’ordre indiqué par l’animateur. Ne pas lui remettre ce rapport avant son premier avis.

| Tour | Corrigé réservé à la confrontation |
|---|---|
| R1 | B atteint exactement 36 sur 40. C conserve une erreur critique. A+ reste non mesurée. |
| EX-17 recevable à 10 h | B atteint 35 sur 40, soit 87,5 %. Les 191 succès courants donnent 226 sur 240, soit 94,17 %. Reporter le choix. |
| Variante indépendante à 13 h | EX-17 expirée ne fonde pas une nouvelle conclusion. Conserver R1 comme historique, signaler le doute et demander une attestation valide. |

## Conditions de gel proposées

1. **Référence documentaire.** Faire contrôler les corrections F01 à F07 en revue sur table, avec les refus, conflits et interruptions. Consigner le verdict, sa preuve et les objections. Faire arbitrer les quatre ADR 16G séparément. Une réserve ouverte sur les droits ou l’identité de la version empêche le gel du socle concerné.
2. **Portée métier.** Confirmer la portée de l’offre numérotée et les cas Gestion de patrimoine et Marchés des capitaux avant de revendiquer la couverture complète du poste. La contre-revue 6E sur base 0.39 demeure séparée.
3. **Qualification locale.** Le cahier révisé distingue 18 cas locaux et 4 extensions. Le rejeu documentaire prépare les essais futurs. Les résultats techniques ne peuvent être exigés comme preuve déjà disponible avant même une décision d’implémentation.
4. **Extensions.** L’absence de compte cloud ou de modèle actif ne bloque pas la revue locale. Chaque voie externe réclame une justification, des permissions, une qualification et un repli propres.

**Décision à consigner** — Version et périmètre retenus, autorité, date, réserves acceptées ou refusées, preuves et prochain contrôle. Aucun accord n’est inscrit par défaut.
