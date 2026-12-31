# 7E · Préparer les livrables d’un mandat d’architecture IA

**Atelier Architecte IA · 0.45 · 30 décembre 2026 · Bibliothèque de conception**

Un mandat appelle une décision identifiable. Commencer par le plus petit document qui permette à la personne habilitée de la prendre. Garder les détails nécessaires à la contradiction dans des annexes référencées. Réutiliser les formats imposés par l’entreprise lorsque ces formats existent.

## Parcours de préparation

1. Choisir une ligne dans la [sélection des 18 activités](Selection_Livrables_7E.csv). Le livrable attendu de 6C reste la cible. Un seul extrait du gabarit peut suffire. X01 exige un mandat de portefeuille.
2. Ouvrir une copie du gabarit principal dans le dossier du mandat. Reprendre l’identifiant, la version et la classe. Consulter les sources selon 6C et limiter les informations selon 6D.
3. Remplir les sections utiles. Pour chaque fait décisif, conserver une référence consultable ou une attestation autorisée. Identifier les inconnues, les propositions et les objections. Une section non applicable demande une justification.
4. Ajouter un complément uniquement si une autre équipe en a besoin pour arbitrer ou vérifier. Reporter les références et la version du calcul original afin d’éviter les doubles saisies.
5. Faire relire. Vérifier les permissions du destinataire, y compris pour les diagrammes, les noms d’applications et les chiffres. Lors d’une reprise, requalifier les pièces retirées ou remplacées. Archiver la décision effective avec son visa distinct du projet.

## Catalogue

| Support | Destinataires | Critère de remise |
|---|---|---|
| [G01 · Fiche de mandat](Gabarits/G01_Cadrage.md) | Commanditaire et architecte | Le commanditaire sait expliquer le bénéfice attendu, l’erreur inacceptable et les exclusions. |
| [G02 · Dossier d’architecture de solution](Gabarits/G02_Solution.md) | Architecte de solution, réalisation et exploitation | L’équipe peut expliquer le parcours dégradé et identifier le propriétaire de chaque frontière. |
| [G03 · Architecture de référence candidate](Gabarits/G03_Reference.md) | Architecture d’entreprise et communautés techniques | Deux contextes et un contre-exemple permettent de délimiter la portée de la proposition. |
| [G04 · Décision d’architecture (ADR)](Gabarits/G04_ADR.md) | Décideur d’architecture et équipes responsables | Une seule décision est identifiée et son statut correspond à une preuve d’arbitrage. |
| [G05 · Dossier de vues C4 et UML](Gabarits/G05_Vues.md) | Architectes, développeurs et responsables de services | Le même identifiant de flux renvoie aux mêmes acteurs, droits et données dans toutes les vues. |
| [G06 · Analyse de sécurité et risques](Gabarits/G06_Risques.md) | Responsables des données, sécurité et risque | Un tiers peut rattacher chaque blocage à une preuve manquante et à une autorité de reprise. |
| [G07 · Protocole et rapport d’évaluation de modèle ou de PoC](Gabarits/G07_Evaluation.md) | Métier, équipe IA et responsables de version | Les seuils précèdent les résultats et les erreurs graves restent visibles. |
| [G08 · Comparaison des options et analyse financière](Gabarits/G08_Comparaison.md) | Commanditaire, FinOps et architecte | Le calcul peut être refait dans la même devise et sur le même horizon. |
| [G09 · Trame de présentation exécutive](Gabarits/G09_Comite.md) | Comité de décision | Le président peut formuler le vote, ses limites et la prochaine preuve en moins d’une minute. |
| [G10 · Feuille de route et conditions de passage](Gabarits/G10_Trajectoire.md) | Responsable de livraison, exploitation et architecte | Chaque étape possède une preuve de sortie, un propriétaire et une solution de retour. |
| [G11 · Demande de commentaires (RFC)](Gabarits/G11_RFC.md) | Experts et équipes impactées | Les objections sont traitées avant le passage à une décision formelle. |
| [G12 · Contrat d’autonomie et de délégation](Gabarits/G12_Autonomie.md) | Responsable du mandat, métier et sécurité | Un refus, une expiration et un effet incertain conduisent chacun à une conduite explicite. |
| [G13 · Note de changement et leçon proposée](Gabarits/G13_Suivi.md) | Responsable de version et communautés de pratique | La portée du changement et le droit de partager la leçon sont vérifiables séparément. |

## Choisir le niveau de détail

| Question reçue | Remise minimale | Quand approfondir |
|---|---|---|
| Devons-nous recourir à l’IA ? | G01, référence et prochaine preuve | G08 si deux options méritent une comparaison. |
| Quel design remettre à la réalisation ? | G02 et les vues utiles de G05 | G06 si les flux changent, G12 si un outil reçoit une délégation. |
| Comment obtenir une position commune ? | G11 pour la consultation | G04 pour consigner chaque arbitrage. G03 pour en proposer la réutilisation. |
| Que doit décider le comité ? | G09, avec les réserves déterminantes | Joindre uniquement les preuves expurgées nécessaires. |
| Peut-on reprendre après incident ? | Priorité à PB-11 et L25. G06 pour l’impact et G10 pour les conditions de reprise | L26 reste un acte séparé. Un tableau de suivi ne vaut aucun visa. |

## Du dossier aux supports d’entreprise

- **Word ou Confluence** — conserver la décision en ouverture et référencer les pièces sensibles dans leur emplacement autorisé. Le dossier initial de 01_Cadrage reste utilisable pour une revue courte.
- **PowerPoint** — utiliser les cinq messages de G09. Afficher le statut et la source sur chaque vue chiffrée. L’exemple HTML est une note synthétique pour le comité.
- **Outil de modélisation** — reprendre les acteurs, conteneurs, flux et états de G05. Les diagrammes Mermaid sont des trames éditables. Le rendu exige un lecteur compatible.
- **Jira** — si une réalisation est autorisée, dériver de G10 une capacité par lot avec résultat observable, dépendances et critère d’acceptation. Les gabarits ne créent aucun ticket.

## Exemple filé · SIM-7D-01

Le [dossier technique](Exemples/Dossier_SIM_7D_01.md) et la [note de comité](Exemples/Note_Comite_SIM_7D_01.html) partent de la même [campagne fictive](../7D/Comparatif_Fictif_7D.csv). La revue vérifie la concordance des chiffres, des réserves et de la décision sollicitée. Le comité reçoit les conséquences et l’équipe reçoit les calculs et conditions de reprise.

**Contrôle avant diffusion.** Une divergence de montant, de version, d’autorisation ou de statut entre deux supports suspend la diffusion de la conclusion concernée. Revenir à la pièce d’origine, faire confirmer la correction et republier les dérivés touchés. Un changement de destinataire impose un nouvel examen des droits.
