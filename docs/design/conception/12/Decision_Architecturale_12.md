# 12 · De la demande métier à une décision d’architecture révisable

**Atelier Architecte IA · v0.57 · 30 décembre 2026 · Conception pour revue**

**Décision proposée dans le cas fictif.** Étudier la recherche hybride sans génération sur les demandes difficiles. Elle atteint de justesse le seuil proposé pour les exceptions. Une seule réponse reclassée suffit à changer l’avis. Avant de financer la suite, faire vérifier ces réponses par le métier et isoler l’apport de la recherche par rapport à une simple correction du vocabulaire.

## 12A · Décomposer le mandat

> **Commanditaire fictif** — Nos conseillers perdent du temps à chercher les exceptions aux procédures. Pouvons-nous utiliser un agent qui répond et qui complète le dossier ?
>
> **Atelier** — Dans le dernier cas difficile, le conseiller a-t-il perdu du temps à trouver la procédure, à comprendre l’exception ou à effectuer la saisie ?
>
> **Commanditaire** — La difficulté est de retrouver l’exception avec les mots du conseiller. La saisie reste humaine.

Dans SIM-12-01, le périmètre est la consultation interne de procédures fictives en gestion de patrimoine. Les résultats des dossiers 7D, 8F et 9E ne sont pas repris. La présente étude ne rend aucune décision de placement ni d’admissibilité client.

| Geste | Critère de réussite | Responsable de la preuve |
|---|---|---|
| Déterminer le périmètre applicable | Population, produit, date et autorité documentaire établis | Propriétaire de la règle |
| Trouver les passages | Le passage pertinent est disponible et accessible dans le délai convenu | Équipe documentaire |
| Vérifier les exceptions | Le conseiller identifie la restriction applicable et rattache la réponse à la bonne version | Métier |
| Mettre à jour un dossier | Hors mandat. Rouvrir G01 et PB-05 avant toute étude de cette action | Commanditaire |

La décision demandée porte sur l’étude à poursuivre. Elle ne vaut ni approbation d’architecture, ni acceptation du risque, ni autorisation de pilote.

## 12B · Poser des hypothèses réfutables

Le registre joint décrit six hypothèses et, pour chacune, une autre explication et l’observation susceptible de modifier la décision. L’architecte commence par la preuve qui peut éliminer le plus de travaux inutiles. Si la procédure manque dans le corpus autorisé, la première intervention porte sur la source.

**Fiche de justification réutilisable.** Pour chaque avis, consigner le mandat et sa révision, la question, le fait daté, la source et sa portée, l’hypothèse concurrente, le contrôle proposé, le résultat, la conclusion limitée, l’objection, l’autorité et le déclencheur de réouverture. Séparer les observations, les déclarations et les hypothèses. Une observation sur une version antérieure reste historique.

## 12C · Sélectionner les architectures candidates

| Signal vérifié | Option de départ dans 7A | Condition pour ajouter de la complexité |
|---|---|---|
| Travail inutile ou doublonné | P01 simplification | Un besoin mesurable subsiste après simplification |
| Règle exacte ou donnée de référence | P02 et P03 | P04 si le délai exige une projection et si le retard est maîtrisable |
| Vocabulaire variable | P05 avec filtres et synonymes | P09 si la recherche lexicale manque des passages présents et admissibles |
| Texte trouvé mais difficile à interpréter | Présentation structurée des extraits | P12 si les citations, les réserves et le gain après relecture sont démontrés |
| Catégorie à estimer sur des exemples étiquetés | P07 avec abstention | Étudier P08 si la question porte réellement sur un score ou une anomalie |
| Parcours variable | P06 à étapes fixes | P16 si le choix des étapes dépend de découvertes imprévisibles et si la délégation est bornée |
| Effet dans le SI | Décision humaine distincte | P17 seulement avec autorité, confirmation, traitement des doublons et reprise définis |

Les profils d’experts de l’Atelier peuvent préparer cette comparaison sans que l’application cible comporte un agent. Les options non retenues gardent leur motif et leur condition de retour dans G08.

## 12D · Décider dans un ordre explicite

1. Vérifier le mandat, la classification, les droits, les destinations, les obligations de preuve et les limites d’autonomie. Une interdiction écarte le geste. Une autorisation inconnue le suspend.
2. Examiner la comparabilité des populations, versions et mesures. En cas d’écart non justifié, ne pas classer les résultats ensemble.
3. Appliquer les critères éliminatoires, puis les seuils par segment. Conserver les échecs visibles même si une autre mesure est excellente.
4. Comparer les options restantes sur la valeur, le délai, le coût complet, l’exploitation et la réversibilité. Si deux options admissibles ne se départagent pas, présenter le compromis à l’autorité et proposer le test qui les sépare.
5. Si aucune option ne passe, proposer le report et les preuves nécessaires. Vérifier séparément le maintien du parcours existant. Une référence historique ne devient pas un repli autorisé par défaut.

## 12E · Comparaison chiffrée sur papier

**Données entièrement inventées.** Les 240 demandes sont identiques pour les trois options. Une résolution utile signifie que le conseiller retrouve dans le délai convenu la bonne version et toutes les restrictions attendues. Une demande compte une fois, même après relance. Les erreurs critiques sont incluses dans les échecs. Les coûts fictifs incluent technologie, exploitation, reprises et travail humain sur la même période.

**Seuils pédagogiques supposés fixés avant lecture des résultats.** Zéro omission critique, au moins 95 % de succès sur les 200 cas courants, 90 % sur les 40 exceptions et au plus 15 CAD par résolution nette supplémentaire par rapport à A. Dans un mandat réel, faire approuver les seuils et les conditions de mesure. Les droits sont supposés recevables uniquement pour les données fictives.

| Option | Courants | Exceptions | Global | Coût complet | Verdict dans l’exercice |
|---|---:|---:|---:|---:|---|
| A · Lexicale filtrée | 190/200 | 24/40 | 89,17 % | 1 200 CAD | 60 % sur les exceptions |
| B · Hybride sans génération | 191/200 | 36/40 | 94,58 % | 1 360 CAD | Seuils atteints de justesse |
| C · B et synthèse citée | 194/200 | 38/40 | 96,67 % | 1 300 CAD | Une omission critique |

B apporte 13 résolutions nettes pour 160 CAD supplémentaires, soit 12,31 CAD par gain net. Le coût complet par résolution de B est de 5,99 CAD, contre 5,61 CAD pour A. Ces deux indicateurs répondent à des questions différentes. Les totaux ne révèlent pas les cas réussis par A et perdus par B. Il faut les résultats appariés avant de conclure à une amélioration robuste.

**Deux points de bascule.** À gain inchangé, le coût maximal de B est de 1 395 CAD. Une hausse de 40 CAD ferait dépasser le plafond. Si un seul succès sur exception est reclassé, B tombe à 87,5 % sur ce segment. Les totaux simulés ne mesurent ni le temps économisé ni la performance réelle d’un modèle.

## 12F · Appliquer les contrôles entreprise et AWS

Pour le scénario local, vérifier l’accès par document et à l’ouverture, même si la connexion repose sur Entra ID. Si Kafka alimente une projection, distinguer date d’effet, ordre d’arrivée et date de retrait. En cas de retard, confirmer la sélection à la source ou suspendre la restitution. Classifier aussi l’index, les représentations vectorielles, les extraits et les traces.

Si B utilise un service AWS, qualifier son socle et ses traitements effectifs. Si C utilise Bedrock, ouvrir la revue générative 7C, documenter modèle, version, destinations et repli selon 7F et 11F. Examiner notamment SEC03, SEC08 et GENOPS03. Une délégation P16 déclenche l’examen agentique, dont AGENTSEC01 et les contrôles de retrait 10C. Consigner l’applicabilité par pratique, le responsable et la preuve attendue. Aucun changement de service AWS n’a été vérifié pour cet exercice.

## 12G · Chercher ce qui invaliderait la recommandation

Confier au relecteur une copie admissible du besoin et du jeu de cas, sans les verdicts, les titres orientés ni le comparatif rempli. Recueillir sa règle de décision avant la confrontation. Les fichiers livrés ici comportent les réponses proposées.

- **Alternative oubliée.** Tester A enrichie d’un glossaire métier sur un jeu distinct. Si elle atteint les seuils et réduit le coût sans dégrader les autres critères, la préférer à B.
- **Cause mal attribuée.** Vérifier si l’exception était absente du corpus, absente des résultats ou omise dans la synthèse. Selon le cas, revoir la source, la recherche ou la génération.
- **Dépendance commune.** Si le collecteur de traces non qualifié est partagé entre B et C, suspendre les flux exposés des deux variantes. Réexaminer A indépendamment.
- **Mesure trompeuse.** Vérifier les doublons, les abandons, les demandes renvoyées à une personne et les cas où le droit change en cours de session.

## 12H · Projet de décision à remettre au comité

**SIM-12-01 / R1 / ADR-01 · Proposition non signée.** Demander au métier de revoir les 40 exceptions, puis comparer le glossaire et la recherche hybride sur un corpus réservé. Maintenir la saisie humaine. Suspendre C pour cette campagne. Différer l’agent, faute de besoin d’investigation variable établi.

Le propriétaire documentaire confirme les sources. Le métier tranche les attendus. L’équipe des accès qualifie le retrait. FinOps confirme le coût complet. L’architecte présente les objections et les réserves. L22, L24 et L28 restent des actes distincts. Une exposition suspectée relève en priorité de PB-11 et L25.

## 12I · Apprendre après décision

Dans G13, relier chaque effet attendu à un résultat observé sur la même population, avec période, version, responsable et limites. Tant qu’aucun résultat admissible n’est disponible, conserver le statut d’hypothèse. Une amélioration du temps de recherche peut coexister avec un allongement de la relecture.

**Leçon candidate** — Tester l’apport d’un glossaire avant de financer une recherche hybride. Ne pas transférer les taux ou le plafond de l’exercice à un autre dossier. Examiner L19 et L06 avant partage. Toute évolution de la méthode passe par L27. Une modification des droits, de la version ou du corpus rouvre les conclusions dépendantes.

**Revue proposée.** Utiliser les dix variations du tableau de revue, masquer les réponses attendues et consigner les écarts. Le chapitre complète 5I et 7D. Il n’ajoute aucun composant exécutable. La validation indépendante 6E reste ouverte.
