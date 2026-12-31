# 15 · Agents, compétences et délégation supervisée

**Atelier Architecte IA · v0.60 · 30 décembre 2026 · Conception pour revue**

**Choix proposé.** Un coordinateur prépare le travail avec l’architecte. Il mobilise les spécialistes pour les questions qui peuvent modifier une décision. Chaque compétence peut être exercée manuellement ou avec une assistance qualifiée. Le nombre de profils ne détermine ni le nombre de processus ni le nombre d’appels à un modèle.

**Repères.** Le chapitre 14 nomme les activités. Le catalogue 15 décrit les gestes réutilisables. La matrice 15 propose leur sélection. Les playbooks portent la méthode, les contrats I01 à I12 les échanges et les actes 5L les autorités. Les codes S01 à S12 sont locaux au chapitre 15. Les citer avec leur chapitre et leur version, par exemple « 15 · S07 · 0.1 », pour éviter la confusion avec les sources de 8D et les codes historiques.

## 15A · Agent principal de coordination

À l’ouverture ou à la révision du mandat, le coordinateur reformule la décision attendue et vérifie ce que les pièces autorisées permettent déjà de conclure. Il choisit l’activité de 14C, puis propose à l’architecte les expertises qui pourraient changer l’avis. Si une seule règle établie suffit, il en cite la portée et justifie l’absence de délégation.

Pour chaque lot, il consigne la question, la preuve minimale, le responsable, les dépendances, la capacité réservée et le motif d’arrêt. Il vérifie les remises L02 et la délégation L21 si nécessaire. Il peut proposer des travaux simultanés sur des questions indépendantes. Il réserve à REX un dossier distinct sans préférence d’auteur.

À la restitution, il rapproche les versions et les droits courants. Il présente les points d’accord, les objections ouvertes et la preuve qui départagerait les options. L’autorité habilitée tranche. Un incident suspecté ou déclaré donne priorité à PB-11 et L25.

## 15B · Onze profils spécialisés

Le déclencheur indique la question à instruire dans un mandat pertinent. Le profil peut être assuré par une personne ou par une assistance qualifiée.

| Profil | Déclencheur | Résultat vérifiable | Limite |
|---|---|---|---|
| SOL · Solution | Plusieurs parcours réalisables | Deux variantes et leurs séquences dégradées | Ne fixe pas les droits. |
| ENT · Entreprise | Standard ou patrimoine réutilisable | Carte datée et justification des écarts | Ne publie aucun standard. |
| IA · Évaluation | Gain IA à démontrer | Comparaison appariée et erreurs par segment | Un score ne prouve aucun droit. |
| AWS · Architecture cloud | Dépendance AWS envisagée | Preuves par pilier et stratégie de sortie | N’autorise aucun transfert. |
| SEC · Sécurité | Accès ou frontière sensible | Matrice des droits et témoins opposés | Connexion insuffisante pour autoriser une lecture. |
| DATA · Données | Source ou usage à qualifier | Filiation, versions et destinataires | Le propriétaire confirme la classe. |
| DIST · Cohérence | Copies ou événements asynchrones | Cas de retard, doublons et rapprochement | Le délai seul ne garantit aucun retrait. |
| RESP · IA responsable | Impact différencié possible | Analyse par population et recours humain | Un écart seul ne démontre aucun biais. |
| FIN · Coûts | Investissement à comparer | Coût par succès et sensibilité | Un gain financier ne compense aucune erreur éliminatoire. |
| OPS · Exploitation | Dégradation ou reprise | Critères de retour et responsables | Le métier fixe les objectifs. |
| REX · Contre-revue | Proposition à contester | Contre-exemple et test décisif | Indépendance à qualifier selon L03. |

## 15C · Douze compétences réutilisables

Le catalogue expose pour chaque compétence son déclencheur, les entrées minimales, l’instruction, la sortie, les conditions d’arrêt, les contrats concernés et un cas témoin. La révision 0.1 correspond à une proposition de fiche. Elle ne déclare aucune capacité installée.

| Travail | Compétences | Exemple de réemploi |
|---|---|---|
| Comprendre | S01 cadrage, S02 preuve, S03 remise, S04 flux | Le responsable des données et le spécialiste sécurité examinent une même référence sous deux finalités distinctes. |
| Concevoir | S05 variantes, S06 investigation | Le coordinateur peut préparer deux options sans ouvrir de lot autonome. |
| Comparer | S07 évaluation, S08 coût, S09 contradiction | Une variante éliminée reste documentée sans être réintroduite par son coût. |
| Restituer | S10 reprise, S11 avis, S12 révision | Le dossier peut changer de titulaire sans transférer les autorisations de l’ancien titulaire. |

**Exemple S07.** L’entrée contient une campagne, un segment, un dénominateur, une règle de réussite et une révision. La sortie distingue le fait observé, le calcul, la limite et la conclusion. Si le jeu commun a changé, demander une nouvelle comparaison des options concernées. Si la seule notation d’une réponse change, réviser les résultats dépendants et conserver l’édition précédente.

## 15D · Sélectionner la prochaine intervention

1. Examiner d’abord les incidents et les gestes interdits. Séparer les opérations encore admissibles du reste du mandat.
2. Retrouver la question de décision du chapitre 14. Si deux activités sont plausibles, demander le résultat attendu seulement lorsque cela change le parcours.
3. Consulter la matrice d’activation. Écarter une compétence dont le résultat est déjà établi sur la bonne version avec les bons droits. Justifier toute omission utile à la revue.
4. Ajouter un complément uniquement si son déclencheur est présent. Le contrôle des droits reste obligatoire pour toute remise, même lorsque S03 ne figure pas dans la ligne. Toute délégation reste encadrée par 10A, 10B et 11B.
5. Vérifier le destinataire réel, les sources, les versions et les plafonds. En l’absence de voie admissible, préparer une demande de preuve ou un avis limité. Aucune substitution silencieuse de modèle, d’outil ou de spécialiste.
6. Avant restitution, rapprocher les lots par révision et par origine. Conserver les désaccords. Arrêter lorsque le prochain travail n’influence plus la décision ni un contrôle requis.

### Exemple de travail parallèle · SIM-12-01, révision R2

| Lot proposé | Question et périmètre | Dépendance |
|---|---|---|
| A · IA | T09, S02 puis S07. Vérifier EX-17 et les résultats par segment sur pièces fictives. | Indépendant de la cartographie des accès. |
| B · DATA | T12, S02 puis S03. Relever les preuves manquantes sur la lecture et les traces. | Ouvrir un lot B2 séparé pour SEC si la destination ou les droits changent. |
| C · REX | T13, S09. Chercher un cas où une moyenne masque l’échec du segment. | Premier avis sur données neutres sans classement ni résumé de A. |
| D · Coordination | T15, S11. Produire le projet de note et distinguer seuil manqué et contrôles non démontrés. | Attend les retours ou la qualification explicite de leur absence. |

Ces lots illustrent la répartition, sans délégation exécutée dans le mandat fictif. FIN peut examiner une sensibilité si le décideur le demande. Il ne peut lever le seuil de qualité. Le rôle AWS n’est requis que pour une dépendance ou une option AWS pertinente. L’examen d’un hébergement de l’Atelier reste distinct de celui de la solution du client.

## 15E · Déléguer une question et contrôler le retour

Le coordinateur désigne un destinataire pour une question précise. Si deux spécialistes interviennent, chacun reçoit un lot distinct. Le coordinateur rapproche leurs conclusions et conserve les objections. En cas de désaccord matériel, il soumet à l’architecte la preuve manquante et la décision concernée.

| Moment | Contrôle attendu |
|---|---|
| Avant remise | Identifier mandat, révision, activité, version de compétence, lot, tentative et échéance. Réserver la charge I02, vérifier les droits I03 et rattacher les bordereaux 10A à la remise I05. Une investigation autonome exige G12 et L21. |
| En cours de lot | Si une source supplémentaire devient nécessaire, demander son admission au coordinateur. Suspendre la branche dépendante. Interdire la sous-délégation hors mandat. |
| Au retour I07 | Rapprocher la tentative, la révision, les droits courants et la consommation. Isoler un retour tardif. Une répétition identique ne produit aucune seconde imputation. |

Pour REX, contrôler aussi les titres et commentaires. Recueillir son premier avis avant de lui révéler les conclusions des autres spécialistes.

## 15F · Donner une instruction vérifiable et recevoir un avis

**Instruction type.** Préciser la question, les seules pièces admises, les opérations permises, les exclusions, le seuil de décision et le motif d’arrêt. Demander au spécialiste de signaler les lacunes sans élargir son accès.

**Contrat de sortie.** Reprendre les identifiants de la demande, l’auteur, la date, le statut et la charge cumulée. Fournir les constats par segment, les références et versions, les limites, les objections et le prochain contrôle. Le coordinateur distingue la recevabilité du rapport de l’admissibilité de la solution.

**Exercice fictif · SIM-12-01 / R2 / T09 · PB-06**

> **Instruction au profil IA** — À partir du cadrage maintenu en R1, de la rectification EX-17 et du comparatif R2, réexaminer B et préparer G07. Conserver les seuils initiaux. Ne lancer aucun essai.

**Extrait du retour attendu.** B réussit 35 exceptions sur 40, soit 87,5 % contre 90 % requis. Le taux global de 94,17 % laisse cet écart ouvert. Proposer une comparaison appariée entre A+ et B sur un jeu réservé. A+ reste sans résultat. Reporter la sélection et soumettre les attendus au métier.


**Traitement du retour.** Un rapport peut être recevable même si la solution échoue. Si l’auteur ou la tentative ne correspond pas, isoler le retour. Si les pièces sont insuffisantes, conserver la lacune et nommer le propriétaire du complément. Si deux avis sont incompatibles sur un même périmètre, présenter leurs preuves séparément et demander à l’autorité compétente de trancher. Une conclusion non étayée ne devient pas un fait par répétition.

## 15G · Mesurer l’apport de chaque agent et du collectif

Avant l’essai, le métier définit dans G07 une résolution utile, les abstentions attendues, les erreurs éliminatoires et les seuils par segment. Réserver des cas distincts du réglage. Comparer sur les mêmes demandes, droits et versions un parcours fixe, un agent unique et la coordination proposée.

| Niveau | Mesure | Épreuve proposée |
|---|---|---|
| Spécialiste | Avis conformes au critère de sortie de 14 et étayés par une preuve admissible, divisés par les lots attribués. Compter les absences de retour. | Retirer une source décisive. Vérifier que l’avis expose la lacune et limite sa conclusion. |
| Coordination | Réserves critiques conservées dans la synthèse sur réserves critiques identifiées par le relecteur indépendant. | Introduire deux avis incompatibles. Une réserve critique masquée bloque la remise. |
| Collectif | Résolutions utiles par demande unique, appels cumulés et coût complet par résolution utile. Rapporter séparément les échecs et le 95e percentile des délais terminés. | Retirer une expertise à la fois sur les cas fictifs. Identifier le gain et le coût attribuables à son intervention. |

Appliquer M7D-16 à M7D-22. Distinguer tentative refusée, effet confirmé et résultat inconnu. Suspendre toute réémission sous statut incertain. Un dénominateur nul rend le ratio indéfini. Conserver la composition la plus simple satisfaisant les critères convenus.

## 15H · Faire évoluer une compétence et préparer le repli

Conserver un identifiant stable et une révision par compétence. Le manifeste de 14G relie cette révision aux instructions, au contrat de sortie, aux dépendances, aux profils qualifiés et au jeu de référence. Chaque changement précise son auteur, son motif et les mandats affectés.

Comparer l’ancienne et la nouvelle révision sur les cas réservés. Rejouer notamment le retrait de droit, le retour tardif et le changement de destination. Une régression éliminatoire suspend la publication. Soumettre le bilan et les écarts au responsable de la méthode pour L27. Chaque mandat en cours conserve sa révision jusqu’à migration examinée, sous réserve des droits courants.

Si la nouvelle révision échoue, vérifier que l’ancienne reste autorisée et compatible. Sinon, passer à la revue humaine admissible ou suspendre le lot. Consigner le résultat dans G13 avant toute nouvelle proposition.


## Protocole de revue

La feuille Evaluation_Agents_15.csv présente quatorze perturbations. Pour un premier avis, communiquer uniquement le cas et sa situation, après vérification du droit de remise. Réserver la réponse attendue à l’évaluateur. Identifier configuration, révision, relecteur et preuve dans le compte rendu. Une erreur critique reste visible indépendamment des autres résultats.

**Limite de cette édition.** Les correspondances documentaires sont contrôlées. Aucun agent, skill exécutable ou connecteur n’est installé. Les quatorze verdicts et la validation humaine indépendante restent ouverts.
