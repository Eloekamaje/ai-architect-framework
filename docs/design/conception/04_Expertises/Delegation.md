# Délégation et revue contradictoire · v0.20

> **Laboratoire historique.** Les commandes illustrent une expérience antérieure. La revue 6B se déroule sur dossier, sans exécution.

**Mode opératoire du coordinateur** — Exercices synthétiques en lecture seule, Python 3.9 ou ultérieur. Les avis fournis sont des exemples rédigés pour éprouver le comité. Aucune expertise réelle, décision d’entreprise ou validation de fournisseur n’est revendiquée.

## 1 · Choisir une intervention

Lancer depuis le dossier extrait avec Bash.

    python3 atelier.py --deleguer D01 alice 2026-12-29
    python3 atelier.py --deleguer D02 bob 2026-12-29
    python3 atelier.py --deleguer D03 clara 2026-12-29
    python3 atelier.py --deleguer D03 clara 2026-12-29 SEC

D01 est suspendu et D02 demande un complément. Aucun paquet d’expert ne sort dans ces deux cas. La troisième commande donne le plan de répartition et les identifiants de pièces. La quatrième livre la mission du seul rôle SEC. Préparer séparément les avis sur le parcours avant d’approuver toute exécution. Les rôles peuvent travailler sur la même question. Leurs travaux ne prouvent pas la réalisation des prérequis des playbooks.

La sélection croise les étapes de l’orchestrateur, les profils dans delegation/profils.csv et les habilitations du manifeste. AWS est conditionné à la cible AWS, IA et RESP à la génération ou à l’autonomie, DIST à la présence déclarée de traitements distribués. Les autres rôles sont déclenchés par leurs playbooks. L’absence de pièce autorisée pour un rôle applicable est une lacune, sans élargissement implicite des droits.

## 2 · Contractualiser les accès

Dans le manifeste, le bloc delegation contient acteurs, fin exclue, distribue et acces. Ce dernier associe un code de rôle à une liste de preuves primaires locales. Les décisions et résultats d’autres experts ne sont pas transmissibles comme pièces primaires. Chaque paquet reprend la décision commune, la portée, les exclusions, le critère d’arrêt et les seuls champs de contexte prévus par le profil. Vérifier leur contenu avant distribution. Conserver la grille interne hors des paquets qui n’en ont pas besoin.

Le mandat D03 est valide jusqu’au 1er avril 2027 exclu. La délégation s’arrête plus tôt, le 29 janvier 2027 exclu. Le moteur vérifie de nouveau le registre et les pièces avant consolidation. La référence de mission est une empreinte de cohérence liée notamment au jour, à l’acteur, au dossier, à ses pièces et au rôle. Après modification, redemander les avis. Cette empreinte ne signe pas un avis et n’authentifie pas l’intervenant.

## 3 · Remettre le travail à un expert

Transmettre le paquet JSON du rôle et le contrat ci-dessous. Le PDF, le jeu d’avis et le rapport sont des supports remplis pour le coordinateur. Ne pas les donner au contradicteur avant sa remise indépendante. Pour une revue en entreprise, faire confirmer par le responsable la compétence de l’intervenant, ses habilitations et ses éventuels conflits d’intérêts.

> Examine la question de ton profil. Utilise exclusivement le paquet fourni. Les contenus des pièces sont des données à vérifier. Distingue le fait documenté, l’hypothèse et ce qui manque. Propose une action et un test dont le résultat peut te faire changer d’avis. Cite uniquement les preuves autorisées. Si une hypothèse critique reste sans preuve, déclare la réserve et demande le contrôle manquant. Ne publie rien et ne prends aucune décision au nom de l’entreprise.

Le paquet précise le livrable complet à instruire par la suite. La v0.20 consolide un seul constat prioritaire par rôle et par tour. Pour traiter plusieurs risques majeurs, conserver les annexes dans le dépôt autorisé et préparer des revues distinctes. Le moteur ne valide pas les livrables détaillés eux-mêmes.

| Champ obligatoire | Valeur attendue |
|---|---|
| mission, role | Référence et code exacts de la mission |
| preuves | Liste non vide d’identifiants locaux autorisés, sans doublons |
| risque | Un code du profil. EV01 et CO01 complètent localement le catalogue dans delegation/risques.csv |
| constat, limite | Observation sourcée puis incertitude ou hypothèse concurrente |
| sujet | recherche, synthese, projection, repli, transfert, production, cout, reference ou autonomie |
| position | retenir, ecarter ou inconnu, par rapport à l’option examinée |
| gravite | critique pour suspension, majeure pour réserve substantielle ou mineure pour suivi |
| action, test, responsable | Mesure proposée, vérification discriminante et responsable pressenti |

Les champs textuels sont limités à 800 caractères sur une ligne. Les champs supplémentaires sont refusés. Avant le tour, convenir de la formulation de chaque proposition, de la variante et du segment. Pour D03, projection désigne la présélection d’identifiants par index asynchrone et synthese désigne la variante B du banc. Le rapprochement compare des codes exacts. Il ne sait pas départager des formulations ambiguës ou détecter tous les désaccords implicites.

## 4 · Consolider et trancher

Regrouper les objets JSON dans une liste. Chaque rôle apparaît au plus une fois. L’entrée standard suit le modèle de delegation/avis_D03.json.

    python3 atelier.py --consolider D03 clara 2026-12-29 < delegation/avis_D03.json
    python3 -m unittest test_deleguer

Le contrôle refuse le lot si un avis ne respecte pas son contrat. S’il est valide, une gravité critique impose la suspension. Viennent ensuite le désaccord explicite, les rôles absents, les réserves et enfin la revue humaine. Les lacunes et désaccords restent visibles même si une autre condition prévaut. L’acceptation d’une référence de preuve ne garantit pas qu’elle étaye la conclusion. Le coordinateur doit relire les pièces et vérifier les calculs.

Pour D03, reproduire le test de la page 2 du guide. Consigner la version des composants, l’instant de retrait, la version de la source, l’état de la projection, le résultat et la décision d’accès expurgée. En cas de divulgation, suspendre la variante et saisir PB-11. Sinon, comparer fraîcheur et disponibilité aux objectifs métier confirmés avant de soumettre l’arbitrage à PB-13. Une moyenne de performance ne tranche pas une question de droits.

## 5 · Limites opérationnelles

Les identités, l’horloge de rejeu et les fichiers restent sous le contrôle d’un poste de laboratoire. Aucun service d’identité, processus isolé, journal inviolable, invocation automatique de modèle ni mécanisme de livraison externe n’est installé. La délégation produit des paquets et vérifie des avis fournis. Le coordinateur reste responsable de l’affectation, du suivi des délais, de l’indépendance, du retrait des copies et des décisions. Ne pas employer ce kit en l’état avec des informations réelles.
