# 16 · Spécifications préalables à l’implémentation

**Atelier Architecte IA · 0.62 · 30 décembre 2026 · Proposition à examiner**

**Décision soumise.** Limiter la première qualification à un parcours local supervisé sur pièces fictives. Le résultat à démontrer est la reprise fidèle d’une décision, y compris après perte d’un droit ou correction d’un résultat. Les cinq tableaux associés constituent le dictionnaire, les transitions, les interfaces, le profil et le cahier d’acceptation. Ils ne sont pas des configurations exécutables.

## 16A · Domaine et responsabilités

Le mandat fixe la responsabilité. Une révision constitue la base d’un avis. Les lots organisent son examen. Chaque demande possède une identité indépendante des tentatives pour reconnaître les répétitions. Les autorités de 5L restent responsables des actes. L’Atelier conserve la portée de ces actes et leurs références admissibles.

~~~mermaid
erDiagram
    MANDAT ||--|{ REVISION : conserve
    CONFIGURATION ||--o{ REVISION : encadre
    REVISION ||--o{ LOT : organise
    REVISION ||--o{ DEMANDE : identifie
    DEMANDE ||--o{ RESERVATION : engage
    DEMANDE ||--o{ TENTATIVE : motive
    LOT ||--o{ TENTATIVE : borne
    LOT ||--o{ AVIS : produit
    REVISION ||--o{ DECISION : documente
    AVIS }o--o{ PREUVE : cite
    PREUVE ||--o{ REMISE : autorisee_par_bordereau
~~~

Vue partielle. Le dictionnaire 16B porte les cardinalités complètes. Une remise peut être retenue avant autorisation. Un avis sans preuve documente une lacune. Une décision peut précéder tout avis, par exemple pour confirmer le périmètre L01.

## 16B · Schémas et invariants

- **Identité.** Les clés composées incluent les clés parentes en entier. Deux lots nommés A dans deux révisions restent distincts. Une référence ne transporte aucune permission. Une identité de demande réutilisée avec un contenu différent déclenche un arbitrage.
- **Types.** Une référence désigne un objet qualifié. Un code provient d’un vocabulaire versionné. Un instant comporte date, heure et décalage horaire. Les intervalles indiquent explicitement leurs bornes. Les charges décimales portent une unité. Les listes vides restent distinctes des valeurs inconnues.
- **Cardinalités.** 1 signifie exactement un, 0..1 facultatif, 1..* au moins un et 0..* zéro ou plusieurs. Une cible de transition est identifiée par son type et sa clé complète. La filiation des dérivés et les dépendances de lots sont sans cycle.
- **Historique.** La version d’état augmente à chaque transition acceptée. La première création attend la version zéro. La révision documentaire évolue lorsque le fond change. Une correction du dossier n’efface ni les versions antérieures ni les restrictions actuelles.
- **Exemple.** SIM-12-01, R2, lot A, demande D01 et tentative 1 identifient le travail sur EX-17. Une preuve R1 n’est utilisable que si son périmètre reste valable en R2 et sa lecture admise.

## 16C · Cycles de vie

Le registre des transitions couvre cinq objets. Les autres objets suivent les invariants de 16B. Une transition absente du registre exige une nouvelle revue. Un refus préserve l’état antérieur, sauf transition distincte de suspension. Un groupe indivisible porte un même identifiant de rapprochement pour tous ses objets. Si une garde échoue, aucune partie du groupe n’est engagée.

| Situation | Règle de cohérence |
|---|---|
| Ouverture TR01 | Créer ensemble la demande initiale, le mandat et R1 sous un profil autorisé. |
| Réservation TR08 et TR18 | Contrôler chaque plafond, puis réserver toutes les unités et changer l’état du lot ensemble. |
| Départ TR09 et TR14 | Un seul départ pour la tentative admise. Une tentative incertaine interdit une nouvelle tentative. |
| Retour TR10 et TR15 | Un retour reçu reste à examiner. Clore le lot par TR11 seulement après rapprochement de toutes les charges. |
| Suspension TR12 et TR16 | Si l’exécution est en cours, suspendre le lot et marquer la tentative incertaine. Conserver les engagements jusqu’au rapprochement TR17 puis TR20. |
| Sortie de suspension | TR21 pour un retour admissible de la même révision, TR13 pour réexaminer avec une nouvelle demande, TR22 pour abandonner avec motif. |
| Décision TR23 à TR25 | La proposition ne confère aucun droit. Rejet et report sont des issues documentées. Un remplacement explicite conserve l’acte antérieur. |

**Révision TR26.** Pour le palier local, préparer une proposition rattachée au parent courant. Comparer le pointeur et la version d’état au dernier instant avant validation. Créer la révision fille immuable, déplacer le pointeur et incrémenter la version d’état dans un même groupe indivisible. Conserver le parent et les réserves. En cas de conflit, ne publier aucune seconde version courante. Conserver le travail concurrent comme proposition distincte. Les retours d’une version antérieure restent isolés. Si la finalité change, ouvrir un nouveau mandat.

**Demande de source.** Suspendre le lot affecté avant de consulter la nouvelle pièce. Une tentative en cours devient incertaine. Exiger la preuve de fin ou d’arrêt et solder les engagements avant TR13. Une nouvelle demande porte une identité distincte. Si la pièce reste refusée, examiner TR22 et conserver la lacune.

**Cas limite.** Un retrait survient après clôture. Le lot historique reste clos. Le retrait bloque les nouvelles restitutions concernées. Une nouvelle révision et de nouveaux lots sont nécessaires pour réexaminer les conclusions invalidées.

## 16D · Interfaces

Le tableau 16D complète les entrées minimales des contrats I01 à I12 du chapitre 11. Quelle que soit la voie de travail, identifier contrat et version, mandat, révision, demande, finalité, classe, auteur et date. Ajouter lot, tentative et version attendue quand ils s’appliquent. Un changement d’état exige la version courante de la cible.

**Traitement du retour.** Séparer le statut de réception du verdict métier. Une réception peut être complète, partielle, refusée ou incertaine. Réutiliser la réponse admise à un doublon seulement après vérification des droits présents. Une absence d’accusé ne prouve pas l’absence d’effet. Ne pas réémettre une action incertaine. Le MVP exclut les écritures métier.

**Frontière de mise en œuvre.** Les contrats sont logiques. Le canal, le stockage et les mécanismes de transport restent ouverts. Un futur adaptateur devra montrer comment il protège le contexte, expose les refus et préserve la corrélation en cas d’interruption.

## 16E · Configuration et extensions

La feuille 16E illustre un seul profil local fictif. La méthode décrit les capacités possibles. L’entreprise fixe la politique. Le mandat réduit le périmètre. L’environnement doit démontrer ses capacités. L’intersection de ces conditions détermine le geste permis. Un droit retiré prévaut même si le mandat référence une ancienne configuration.

**Ajouter une extension.** Identifier propriétaire et version, contrats concernés, données visibles, destinations, pouvoirs, coût, modes de panne et chemin de sortie. Vérifier la compatibilité sur un mandat synthétique. Instruire séparément le connecteur, l’inférence et la délégation. Une extension inconnue reste inactive. Un retour arrière exige un profil toujours recevable.

## 16F · Stratégie d’acceptation

Le cahier distingue dix-huit cas locaux et quatre cas d’extension. Chaque interface possède au moins un cas local. Les rôles techniques sont représentés par des participants et des pièces fictives. Un champ de verdict vide signifie « non joué ».

1. Rejouer d’abord AC13 sur les pièces de 13, sans historique de conversation ni corrigé R2. Donner EX-17 après la première synthèse. Confronter ensuite calculs, réserves et état de décision.
2. Vérifier les refus, doublons, interruptions et retraits. Pour chaque cas conserver l’entrée, l’état initial, les transitions observées, la sortie, les écarts, le responsable et la révision. Séparer la preuve de revue de toute donnée dont la conservation est interdite.
3. Proposer pour chaque cas un verdict conforme, écart ou indéterminé. Un cas indéterminé reste ouvert. Pour clore le palier local, exiger les dix-huit résultats conformes sur la même base ou un nouvel arbitrage documenté de périmètre. Toute exposition interdite, imputation double ou attribution erronée d’autorité bloque la qualification.
4. Pour une extension, rejouer les cas locaux affectés et les cas additionnels applicables. Une réussite sur table ne prouve pas le comportement d’un futur composant. La validation technique nécessitera des essais distincts une fois l’implémentation autorisée.

## 16G · Décisions d’architecture soumises à revue

Les quatre ADR restent proposés. Le décideur d’architecture consigne séparément pour chacun la portée, la date, les objections et son arbitrage L22.

| ADR | Choix proposé | Alternative examinée | Conséquence | Réexaminer lorsque… |
|---|---|---|---|---|
| 16-01 | Réunir coordination, preuves et avis dans une application modulaire locale. | Un service par responsabilité. | Moins de dépendances à exploiter, mais une interruption peut toucher plusieurs fonctions. Prévoir la continuité manuelle L20. | Une frontière de confiance ou un objectif de disponibilité impose une isolation supplémentaire. |
| 16-02 | Conserver le mandat versionné comme référence de reprise. | Reprendre depuis la conversation du dernier outil. | Chaque remise exige une sélection explicite des pièces et une nouvelle vérification des droits. | Un changement d’environnement empêche de restituer une preuve ou une réserve admissible. |
| 16-03 | Séparer méthode publiée, profil d’entreprise et dossiers de mandats. | Distribuer une archive commune enrichie par chaque équipe. | Documenter les combinaisons compatibles et les migrations. | Une mise à jour rompt un contrat ou rend un mandat illisible. |
| 16-04 | Activer des compétences à la demande sous supervision humaine. | Mobiliser simultanément tous les spécialistes par défaut. | L’architecte justifie les expertises retenues et les omissions. | Une comparaison contrôlée montre un gain de qualité ou de délai compatible avec les droits et le budget. |

## 16H · Périmètre du futur MVP et trajectoire

**Objectif.** Un architecte doit pouvoir reprendre localement SIM-12-01 sans historique de conversation, expliquer pourquoi le choix change et produire une note révisée.

1. **Cadrer et comparer.** Sur pièces fictives remises manuellement, préparer G01, G08 et G09. Vérifier que la proposition R1 conserve les seuils du métier et l’omission critique de C.
2. **Reprendre et corriger.** Partir de G10, puis présenter EX-17. Attendre 35 succès sur 40 pour B, une proposition de report et une R1 intacte. Rejouer avec une pièce retirée. La conclusion dépendante reste suspendue.
3. **Qualifier la coordination.** Simuler deux demandes indivisibles de quinze minutes sur vingt disponibles. Après arbitrage, vérifier un seul engagement et cinq minutes restantes. Répéter la demande sans double débit.

**Sortie proposée.** Un relecteur indépendant doit reproduire les trois séquences, relever toute divergence et vérifier chaque correction. Toute exposition interdite ou décision attribuée à tort bloque le passage.

**Exclusions.** Aucun connecteur actif, modèle requis, appel distant, mandat réel, envoi externe ni écriture métier. Après qualification, étudier séparément un connecteur en lecture seule, une inférence Bedrock et une délégation bornée. Chacune exige son propre besoin, ses preuves et son repli. Aucun lancement n’est autorisé par cette feuille de route.


**Complément de qualification 17.** Pour AC13 et AC20, utiliser les entrées séparées de l’exercice 17. AC22 simule une exposition déjà survenue. Son critère de réussite porte sur sa détection et son traitement. Une exposition réelle demeure éliminatoire. Les cas locaux utilisent des rôles humains sur données fictives, sans activation d’agent.

**État de la revue.** Les relations documentaires et les destinations des transitions ont été vérifiées. Les verdicts sont vierges. La contre-revue humaine et les arbitrages d’architecture restent ouverts.
