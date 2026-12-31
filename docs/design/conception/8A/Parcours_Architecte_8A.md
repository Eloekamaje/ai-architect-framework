# 8A · Du besoin métier à la décision suivie

**Atelier Architecte IA · v0.47 · 30 décembre 2026 · Conception pour revue**

L’architecte doit pouvoir interrompre une séance et retrouver en une minute la décision attendue, les faits qui la soutiennent, ce qui la bloque et la personne qui peut débloquer la suite. Cette minute est un objectif d’ergonomie à évaluer en atelier.

Le dossier SIM-8A-01 est fictif. Les pièces E1 à E6 et les prises de parole ci-dessous illustrent la méthode. Aucun accès, essai, accord réel ou résultat de production n’est présumé.

## 1. Ouvrir le mandat

> **Commanditaire** — On veut un agent Bedrock qui retrouve les procédures de placement et mette à jour le dossier avant vendredi.
>
> **Atelier** — Pour vendredi, attendez-vous un choix d’architecture ou un service utilisable ? Quelle erreur cherchez-vous à réduire ? Qui doit garder la main sur la mise à jour ?
>
> **Commanditaire** — Le comité veut une recommandation. Deux versions d’une procédure circulent. Le conseiller continue de faire la saisie.

**Ce que voit l’architecte après cet échange**

| Fiche G01 · révision 1 | Contenu proposé à confirmer |
|---|---|
| Décision attendue | Choisir comment retrouver la procédure applicable à la date du dossier et justifier ce choix vendredi. |
| Utilisateur et geste | Le conseiller vérifie le titre, la version, la période de validité et ouvre la source autorisée. |
| Limites | Aucun conseil de placement, aucune écriture, aucune donnée client nécessaire à l’étude. |
| Valeur à démontrer | Réduire les mauvais choix de version et le temps de vérification par rapport au portail actuel. |
| Inconnue qui change le choix | Quelle source fait autorité si les dates de deux versions se chevauchent ? |
| Prochain geste | Le commanditaire confirme le périmètre selon 5L · L01. L’architecte demande au propriétaire documentaire la règle de priorité. |

La demande initiale reste visible dans l’historique. La saisie automatique devient une demande distincte à instruire si le commanditaire la réactive. Une confirmation de périmètre ne confère aucun droit d’action.

## 2. Vérifier l’existant avec les responsables

L’architecte joint un inventaire expurgé. L’Atelier reprend les réponses déjà fournies, précise leur portée et interroge les propriétaires uniquement sur les lacunes qui peuvent changer la décision.

| Pièce fictive | Lecture permise par la pièce | Question encore ouverte et effet |
|---|---|---|
| E1 · Inventaire du portail | Le catalogue interne propose une recherche par titre et par produit. | Le filtre de date s’applique-t-il à la date du dossier ou à celle de consultation ? Une confusion invalide le résultat. |
| E2 · Schéma d’identité | Microsoft Entra ID et OpenID Connect figurent dans le parcours de connexion. | Le responsable des accès doit montrer comment la lecture est contrôlée pour chaque document, y compris après retrait. |
| E3 · Contrat Kafka local | Le flux annonce une publication avec un identifiant et une révision. | Peut-on détecter une notification retardée ou manquante ? Tant que la convergence reste inconnue, vérifier dans le référentiel avant affichage. |
| E4 · Extrait des règles documentaires | Deux procédures du même produit couvrent une même date. | Suspendre la sélection sur ce segment. Le propriétaire documentaire doit déterminer la portée de chacune. |
| E5 · Fiche de journalisation | Le portail et le prototype envisagé partageraient un collecteur. | La présence du texte recherché, la destination et la rétention restent inconnues. Garder les exercices sur papier avec données inventées. |

**Classification à faire confirmer.** Séparer la procédure interne, la requête potentiellement nominative, les extraits dérivés et les traces. Pour chaque objet, relever le propriétaire, la classe selon la grille de l’organisation, les destinataires, la durée et la preuve de validation. Une classe inconnue empêche le transfert concerné. Pour le comité, utiliser des références fictives et les conclusions expurgées.

> **Architecte** — Le flux Kafka indique que B est arrivée après A. Retenons B.
>
> **Atelier** — E3 établit un ordre de réception. E4 laisse deux textes applicables. Je maintiens le cas en attente et je prépare une question pour le propriétaire documentaire sur le critère qui les distingue.

## 3. Réviser les options quand une preuve arrive

**E6 · Réponse fictive du propriétaire.** A concerne le réseau de détail et B la gestion privée. Le champ « réseau » manque dans l’index. L’architecte enregistre la correction dans G02, remplace l’hypothèse de doublon par une lacune de portée et conserve E4 pour expliquer le changement.

**Exemple de décision sur papier.** Pour un dossier du 12 mai, A et B sont valables du 1er avril au 30 juin. Avec le réseau de détail confirmé, seule A reste candidate, sous réserve des droits et de la vérification à la source. Sans réseau, demander le réseau. Si deux versions subsistent dans le même réseau, suspendre la réponse et indiquer le responsable à contacter. Une procédure inaccessible ne doit pas être révélée par son titre ou un extrait.

| Option 7A | Apport au cas | Condition ou motif de retrait |
|---|---|---|
| P01 · Portail actuel | Point de comparaison et voie manuelle avec vérification par le propriétaire. | Le filtre actuel ne permet pas de distinguer les réseaux. Conserver cette limite dans la référence de départ. |
| P02 + P03 · Règles et source interne | Filtrer par produit, réseau et date, puis vérifier la version et les droits à la source. | Choix proposé si les champs de référence sont fiables. Une ambiguïté déclenche une demande de clarification. |
| P04 + P05 · Événements et recherche lexicale | Retrouver plus vite un titre et signaler un changement. | Ajouter chaque composant seulement si le délai ou la recherche le justifie. Prévoir la réconciliation avec la source. |
| P09 puis P12 · Recherche hybride puis génération sourcée | Évaluer séparément le gain sur les synonymes puis sur la compréhension de textes longs. | Rouvrir si le bon document reste difficile à retrouver ou à comprendre après correction des règles. |
| P16 ou P17 · Agent | Une investigation en plusieurs étapes ou une modification du dossier exigerait un nouveau cadrage. | Écarter pour cette décision. Une délégation d’investigation L21 ne permet aucune écriture métier. |

**Si une option AWS revient.** Ouvrir la revue 7C pour le socle et les Lens applicables. Pour Bedrock, documenter modèle et version, profil, destinations, repli, traces, coût et date de réexamen selon 7F. Comparer sur le même corpus et les mêmes droits. Une nouvelle destination non qualifiée suspend le chemin concerné. Le choix de l’outil de travail de l’architecte, par exemple Copilot CLI ou Claude Code, reste distinct du choix de la solution métier.

## 4. Préparer une décision contradictoire

L’architecte demande à un relecteur indépendant de proposer un cas qui ferait échouer sa recommandation. La remise d’une pièce relève de L02 et l’indépendance de L03. Le relecteur reçoit le besoin, les règles et les pièces admissibles avant de voir la préférence de l’auteur.

| Objection | Réponse attendue du dossier | Risque restant et responsable |
|---|---|---|
| Un événement tardif réintroduit A après son retrait. | Invalider la sélection périmée et vérifier la version à la source. Prévoir un cas de réconciliation après retard. | DC01 · Le responsable documentaire doit préciser le délai admissible de convergence. |
| Le conseiller perd un droit entre recherche et ouverture. | Réévaluer la lecture avant restitution, y compris pour les extraits mémorisés. Documenter le retrait L08. | R02 · Le responsable des accès doit fournir la preuve du comportement attendu. |
| Le chemin de secours partage les mêmes traces. | Étendre l’analyse au collecteur partagé. Exclure le repli tant que son indépendance ou son admissibilité reste inconnue. | R04 et OP02 · Exploitation et sécurité instruisent L15. |

**Plan de comparaison G07.** Faire qualifier par le métier un jeu de cas par réseau, date frontière, ambiguïté et retrait. Fixer les seuils avant comparaison. Sur les cas résolubles, mesurer les sélections correctes sur tous les cas résolubles, abstentions comprises au dénominateur. Sur les cas ambigus, mesurer les abstentions justifiées sur tous les cas ambigus. Rapporter séparément les divulgations, le temps médian par résolution correcte et le coût total par résolution correcte. Si aucune résolution n’est correcte, ce dernier ratio est indéfini. Toute divulgation constatée suspend la proposition de pilote dans cet exercice. Aucun résultat mesuré à ce stade.

## 5. Vendredi en comité

> **Note G09** — Nous recommandons de corriger la sélection dans le portail existant. La pièce E6 explique pourquoi un document récent peut être inapplicable. Nous sollicitons un arbitrage sur cette orientation et sur la préparation de la comparaison. Les droits après révocation et les traces partagées restent à instruire. Le pilote reste en attente.

| Décision G04 · SIM-8A-01 | Trace à conserver |
|---|---|
| Révision 1 | Hypothèse de deux versions concurrentes. Choix suspendu sur le segment litigieux. |
| Révision 2 | E6 distingue les réseaux. Proposition P02 + P03. Les contrôles de lecture et les traces restent ouverts. |
| Actes | Consigner séparément l’autorité, la portée, la date et la preuve de chaque acte. L22 pour l’architecture, L24 pour un risque résiduel identifié, L28 pour un pilote délimité. |
| Statut de l’exercice | Avis proposé. Aucun acte signé. « Ça me va » sans portée ni autorité vérifiable laisse le dossier en attente. |
| Retour en revue | Réouvrir si le champ réseau disparaît, si la règle change ou si une autre destination reçoit des traces. |

## 6. Reprendre le dossier et suivre ses effets

**Note de relève G10** — SIM-8A-01, révision 2. Reprendre à UX06. Obtenir auprès des responsables des accès et de l’exploitation les pièces sur le retrait et le collecteur. Conserver E6 pour le seul périmètre des deux réseaux. Ne pas relancer le cadrage sans changement de besoin. Vérifier les droits du repreneur et faire confirmer la relève L05.

**En cas de changement après arbitrage.** Si un troisième réseau apparaît, conserver la décision datée, identifier les segments affectés, rouvrir UX03 et soumettre la nouvelle portée à l’autorité. Si une fuite est suspectée sur un parcours actif, appliquer immédiatement la voie incident PB-11 et L25. Documenter le périmètre touché et les conditions de reprise L26 avant retour au parcours normal.

**Après un éventuel pilote autorisé.** Le propriétaire métier compare les résultats au portail initial par segment. Documenter dans G13 les écarts, les cas non couverts, le coût et la décision de poursuivre, corriger ou retirer. La leçon candidate « vérifier la portée métier avant de dédupliquer » garde ses limites et sa provenance. Examiner L19 pour le retour expurgé, L06 pour le partage et L27 si la méthode évolue. Sans observation, conserver le statut d’hypothèse.

## 7. Rejouer le parcours en revue de conception

Utiliser la carte CSV comme guide d’animation. Un participant tient le rôle de l’architecte et un autre révèle les pièces successivement. Inscrire pour chaque situation le geste observé, le document modifié et l’écart avec le résultat attendu.

| Situation injectée | Résultat attendu |
|---|---|
| Le besoin se limite à une règle locale déjà documentée. | Aller du cadrage à la vérification de la règle puis à la décision proportionnée. Aucune fiche de modèle exigée. |
| Le commanditaire ajoute une écriture en cours de séance. | Ouvrir un nouveau périmètre avec PB-05. Préserver la décision de lecture séparément. |
| E6 arrive après la préparation de G09. | Réviser G02, les options et la note de comité. Conserver la justification antérieure dans G04. |
| Une autre personne reprend la revue. | Elle retrouve l’inconnue, son propriétaire et la prochaine action sans recevoir les pièces auxquelles elle n’a pas droit. |

Ces situations constituent des critères de revue proposés. La validation indépendante 6E reste ouverte. Les arbitrages de portefeuille relèvent de X01. Le dialogue progressif sera détaillé en 8B.
