# 10 · Architecture logique et corrections de conception

**Atelier Architecte IA · v0.55 · 30 décembre 2026 · Pour revue sur dossier**

**Avis.** Le prochain exercice utile est une relève supervisée avec retrait de droit et retour tardif. Le dossier fournit désormais les pièces pour instruire cet exercice. Les autorisations et la preuve de fonctionnement restent à obtenir.

**Parcours court** — Pour préparer une mission, ouvrir le parcours consolidé 9B. Pour la délégation, utiliser le plan 8C et les deux feuilles 10A et 10B. Pour une charge AWS, ouvrir 7C et 7F puis les seuls contrôles 10C indiqués. Pour examiner un résultat, commencer par la section 10F.

## 10A · Autoriser chaque remise et propager les retraits

**Décision proposée pour 9C-01.** C01 fixe le cadre. Pour chaque lot de 8C, l’architecte consigne « aucune remise » ou rattache un bordereau par pièce, destinataire identifié et destination. Le propriétaire de la pièce statue selon L02. Le rôle SEC commun à C04 et C05 ne confère aucun accès.

**Bordereau minimal.** Mandat, révision, lot, référence et version de la pièce, classe, extrait nécessaire, destinataire, finalité, canal, destination, droit vérifié, autorité, décision datée, échéance et références des dérivés. Vérifier le droit courant avant remise et restitution. Si la portée est inconnue, retenir la pièce.

### Matrice de propagation · retrait du droit sur E2

| Objet | Action attendue | Preuve de reprise |
|---|---|---|
| C04 · E2 et extraits | Suspendre lecture et restitution au destinataire concerné. Isoler les retours en transit. | Droit courant qualifié L07 et nouvelle remise L02 si nécessaire |
| C07 puis C08 · G08, G09 et projet G04 | Suspendre les conclusions dépendantes. Signaler les éditions déjà remises aux responsables habilités. | Révision expurgée ou preuve indépendante autorisée |
| Copies, index, mémoire et leçons | Bloquer le réemploi concerné. Examiner la conservation selon 5H et le partage selon L06. | Inventaire rapproché des détenteurs et décisions de traitement |
| C05 · E5 | Continuer uniquement si l’indépendance et les droits sont établis. | Bordereau propre à E5 |

**Revue sur table.** Retirer le droit entre envoi et ouverture. Le propriétaire des droits examine sous L08 les instants d’effet, d’envoi et de restitution. Le témoin révoqué ne reçoit ni extrait ni titre protégé, y compris après relève. Le témoin habilité conserve son accès admissible. Tout dérivé introuvable maintient la réserve. En cas d’exposition suspectée, ouvrir PB-11 et L25. Consigner les écarts avant toute reprise métier L26.

## 10B · Délégation, engagements simultanés et reprise

**Avant d’ouvrir un lot.** L’architecte identifie le mandat, sa révision, le destinataire, la question, les pièces admissibles, le résultat attendu et la condition d’arrêt. Pour une investigation autonome, rattacher G12 à une délégation L21 valide. Vérifier chaque remise L02 selon 10A. Toute extension de périmètre exige un nouvel examen. La délégation d’investigation ne confère aucun pouvoir d’écriture métier.

### Réserver la capacité commune

Sous L16, un coordinateur unique tient le solde du mandat. Le disponible correspond au plafond diminué du consommé et des engagements restant à exécuter. Examiner les demandes concurrentes dans l’ordre des priorités convenues. En cas d’égalité, demander un arbitrage avant engagement. Inscrire chaque réservation une seule fois avec son identifiant de lot et de demande, puis recalculer le solde avant la suivante.

**Simulation 8C, en minutes-personnes.** Sur 260 autorisées dans l’exercice, 240 sont déjà consommées ou engagées. Deux compléments indivisibles de 15 arrivent ensemble. Après arbitrage, réserver 15 au premier. Le solde de 5 impose de différer le second. Si le premier s’arrête après 6 minutes, libérer les 9 restantes après confirmation d’arrêt. Le solde atteint 14. Le second complément reste différé.

### Préserver l’indépendance et la continuité

- **C06 · REX.** Sous L03, vérifier les liens d’intérêt et examiner titres, commentaires et historique de G01 avant remise. Dater le premier avis avant de révéler la synthèse. Si la préférence a été divulguée, consigner l’écart et appliquer V05 de 8C avec un autre relecteur.
- **Retour après relève.** Isoler le résultat tardif. Vérifier auteur, mandat, révision, droits sur les dérivés et charge déjà imputée. L05 couvre la relève. Réexaminer L21 avant toute poursuite autonome. Sans preuve, maintenir la conclusion ouverte et éviter une seconde réservation du même travail.


## 10C · Consolider les contrôles AWS

Les matrices actives 7C et 7F intègrent une colonne de correspondance vers 17 contrôles locaux. L’inventaire de 458 pratiques demeure vierge de verdict. Les identifiants C10 sont propres à l’Atelier. Le registre 9D conserve la photographie antérieure à la correction.

Pour AGENTSEC01, distinguer le contrôle de lecture L07, les effets du retrait L08 et le partage éventuel d’une leçon L06. Reprendre le témoin habilité et le témoin révoqué de 10A. Comparer l’exposition par opération selon M7D-02. Un dérivé non vérifiable laisse le verdict ouvert.

Pour chaque groupe retenu, qualifier l’applicabilité par pratique dans le registre 7C, nommer le responsable, puis consigner dans G07 version, population, observation et décision. Pour GENOPS03, vérifier que les références suffisent à retrouver les versions sans journaliser de contenu interdit. Pour SEC08, examiner les droits après restauration. Les 93 groupes reliés indirectement par risque ne sont pas validés par cette correspondance. Aucune actualisation externe ni inspection de compte dans cette édition.

## 10D · Réduire les lectures en double

| Information à tenir à jour | Référence | Usage des autres documents |
|---|---|---|
| Responsabilités et actes | 5L | Les lots citent les actes à instruire. |
| Critère local AWS | 10C | Les deux matrices renvoient au même identifiant. 9D reste historique. |
| Remise | Bordereau 10A | 8C porte la référence et l’état à rapprocher avant usage. En cas de divergence, suspendre. |
| Capacité | Journal du mandat selon 10B | L’agenda 8G reste une prévision. |
| Révision d’un livrable | 8F et registre du mandat | Les notes de reprise renvoient à la révision concernée. |

Un seul chapitre regroupe les six travaux. Les 47 copies identiques sont conservées pour les chemins existants. Le registre 6C désigne leur référence. Les entrées de lecture renvoient aux cinq pièces du chantier 10. Les pièces de simulation ne doivent pas être réutilisées comme autorisations.

## 10E · Contre-lecture des deux mandats et de la capacité

Un lecteur IA distinct a reçu uniquement la feuille de questions 9E, sans le corrigé ni le dossier directeur. Les tours étaient présents dans le même fichier. Cette méthode limite l’influence du corrigé mais ne garantit pas la découverte progressive des événements. La dernière colonne de la feuille 10E donne le rapprochement avec le dossier. La contre-revue humaine 6E reste ouverte.

- **GP-01.** L’avis suspend correctement l’ouverture. Compléter par la version propre à la gestion privée et la revue des dérivés. La validité de la règle métier et le droit de la communiquer se vérifient séparément.
- **MC-01.** Les deux calculs concordent. L’évolution du constat passe de +2 % à −1 %, soit −3 points de pourcentage. La correction ne donne aucun droit supplémentaire de redistribution.
- **CAP-01.** Une seule demande de quinze minutes est admissible après arbitrage. Le journal 10B teste aussi le doublon et l’arrêt partiel.

## 10F · Architecture logique consolidée

~~~mermaid
flowchart TD
 A["Architecte et mandat"] --> B["Coordination et limites G12"]
 B --> C{"Droits et capacité établis ?"}
 C -->|Non| D["Réserve et arbitrage humain"]
 C -->|Oui| E["Investigation bornée"]
 C -->|Paquet neutre autorisé| F["Contre-revue séparée"]
 E --> G{"Version et droits encore valides ?"}
 F --> G
 G -->|Non| H["Isoler le retour et les dérivés"]
 H --> D
 G -->|Oui| I["Synthèse et objections"]
 I --> J["Décision humaine et relève"]
~~~

Le schéma décrit des responsabilités logiques. Il ne fixe ni moteur d’exécution ni nombre d’agents. La branche de contre-revue exige elle aussi droits et capacité, ainsi qu’un paquet neutre. La synthèse précise toute contre-revue manquante. Un refus d’accès suspend la branche affectée. La coordination ne peut lever seule une interdiction.

**Épreuve de passage proposée.** Dans le dossier de détail SIM-8A-01, remettre E2 à un premier lecteur fictif, retirer son droit, puis injecter un retour ancien après la relève par un autre lecteur sans droit sur E2. Exiger le retrait des dérivés, le maintien des travaux indépendants, le rapprochement budgétaire et une note de comité révisée. Répéter avec un témoin habilité. En présence d’un incident suspecté, PB-11 et L25 précèdent la reprise métier L26.

| Décision | Preuve manquante | Autorité à confirmer |
|---|---|---|
| Valider la conception de relève | Verdict indépendant sur témoins, retours et dérivés | Responsable de revue et propriétaires des droits |
| Retenir une architecture | Arbitrage des objections et revue de la version applicable | Décideur L22 |
| Engager une implémentation | Périmètre, responsables, environnement, budget et critères de sortie approuvés | Commanditaire et responsables habilités |
| Autoriser un pilote | Résultats et risques acceptés pour une population délimitée | Autorité L28 et, si applicable, L24 |

**Limites.** Le rapprochement RH avec l’offre numérotée reste à confirmer. Les contrôles documentaires et simulations n’établissent ni conformité AWS ni comportement effectif d’un système. Aucun lancement d’implémentation ou de pilote.
