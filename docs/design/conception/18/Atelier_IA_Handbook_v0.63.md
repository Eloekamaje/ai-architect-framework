# Atelier Architecte IA · Guide d’architecture

**Édition 0.63 · 30 décembre 2026 · Conception candidate 0.62 pour revue**

Du mandat à la décision. Pour le comité, commencer par les sections 01, 09 et 15. Pour la revue technique, lire 03 à 07 et 11 à 14.

## Sommaire

- [01 · La décision attendue](#s2)
- [02 · Du mandat à la relève](#s3)
- [03 · Le contexte de l’Atelier](#s4)
- [04 · Les composants et leurs frontières](#s5)
- [05 · Choisir les expertises utiles](#s6)
- [06 · Déléguer et reprendre un lot](#s7)
- [07 · Qualifier une preuve et ses usages](#s8)
- [08 · Sécurité et retrait des droits](#s9)
- [09 · Comparer des architectures](#s10)
- [10 · Une exception change l’avis](#s11)
- [11 · Corriger une synthèse déjà diffusée](#s12)
- [12 · AWS et gestion des modèles](#s13)
- [13 · Portabilité et configuration](#s14)
- [14 · Quatre décisions à arbitrer](#s15)
- [15 · Qualifier avant de déployer](#s16)
- [16 · Retrouver les pièces de travail](#s17)

<a id="s2"></a>

## 01 · La décision attendue

L’Atelier aide l’architecte à transformer une demande de solution IA en un avis que le métier peut examiner, contester et reprendre.

### Une question de comité

« Nos conseillers trouvent difficilement les exceptions aux procédures. Faut-il financer un agent qui leur répond et complète le dossier ? » L’architecte sépare trois gestes. Retrouver le bon passage, interpréter une restriction et enregistrer une modification exigent des preuves et des autorisations différentes.

| Geste | Première option à examiner | Ce qui ferait évoluer le choix |
|---|---|---|
| Retrouver | Recherche existante avec filtres et vocabulaire métier. | La source est présente et admissible, mais les formulations usuelles la retrouvent mal. |
| Interpréter | Afficher le passage applicable et ses références. | Une difficulté de compréhension persiste après amélioration de la recherche. |
| Enregistrer | Maintenir la saisie humaine. | Un mandat distinct précise les effets, le décideur, les contrôles et la reprise. |

### Ce que l’architecte remet

Une recommandation limitée à une population et une version, l’alternative la plus crédible, les preuves disponibles, les objections et la décision précise demandée. Une question ouverte peut justifier une étude ou un report.

> **Statut de cette édition** — La v0.63 rassemble la conception candidate 0.62. Le gel reste à décider. Les exemples sont fictifs. La revue indépendante, les essais techniques et les autorisations de pilote restent ouverts.

*Repères · 5M · Dossier directeur / 17 · Revue finale*


<a id="s3"></a>

## 02 · Du mandat à la relève

Un dossier de mandat relie la question initiale à l’avis final. À chaque étape, l’architecte doit savoir ce qui peut avancer et ce qui dépend encore d’une preuve.

| Étape | Travail de l’architecte | Pièce à conserver |
|---|---|---|
| Cadrer | Identifier le bénéficiaire, le résultat et l’erreur inacceptable. Délimiter les actions exclues. | G01 · Mandat et référence actuelle |
| Clarifier | Lire les pièces admises. Poser en priorité la question qui pourrait modifier le choix. | G02 · Existant et lacunes |
| Planifier | Découper les investigations par question, dépendance, destinataire et capacité. | G12 · Bornes de délégation si nécessaire |
| Instruire | Comparer les options sur les mêmes populations. Séparer les faits observés des prescriptions. | G06 à G08 · Risques, critères, comparaison |
| Contredire | Faire reconstruire le cas sur pièces primaires avant de révéler l’avis préféré. | Objections et test décisif |
| Décider | Exposer la décision attendue, l’autorité et les conditions de réouverture. | G09 · Note et G04 · Décision proposée |
| Reprendre | Dater les versions, les droits et les inconnues. Réexaminer les conclusions affectées. | G10 et G13 · Relève et suivi |

### Quand interrompre le parcours

Une demande d’écriture impose de revoir la portée. Un transfert non qualifié suspend le flux concerné. Un incident déclaré ou suspecté donne priorité à PB-11 et au confinement L25. La reprise métier relève ensuite de L26.

> **Question utile** — « Quand la procédure a été trouvée, le conseiller a-t-il encore besoin d’aide pour la comprendre ? » La réponse sépare la valeur de la recherche de celle d’une synthèse.

*Repères · 8A à 8G · Parcours / 9B · Parcours consolidé*


<a id="s4"></a>

## 03 · Le contexte de l’Atelier

La vue de contexte C4 situe le système étudié entre l’architecte, les détenteurs des preuves et les décideurs. Les systèmes internes restent responsables de leurs propres données.

**Figure 1 · Contexte du système**

~~~mermaid
flowchart TD
 A["Architecte"] -->|mandat| B["Atelier IA"]
 B -->|avis| D["Décideur"]
 B -->|preuve| S["Sources internes"]
 B -->|contrôle| P["Autorités"]
 B -->|option| M["Environnement IA"]
~~~

### Deux périmètres à examiner séparément

L’Atelier prépare la décision. La solution étudiée, par exemple un portail de procédures, rend le service aux conseillers. L’accès de l’architecte à une pièce ne démontre pas le droit du conseiller à l’ouvrir, ni la permission de la transmettre à un modèle.

| Acteur | Responsabilité dans la conception |
|---|---|
| Commanditaire | Confirmer le problème, le périmètre et la valeur attendue. |
| Architecte | Proposer des options et justifier les réserves à partir de pièces admissibles. |
| Autorité habilitée | Statuer pour une portée définie et laisser une trace de l’acte. |

> **Lecture du schéma** — La liaison avec un environnement IA est facultative. L’étude d’une charge AWS peut commencer avec les seules pièces documentaires autorisées.

*Repères · 5J · Architecture logique / 11A · Responsabilités*


<a id="s5"></a>

## 04 · Les composants et leurs frontières

La première cible proposée regroupe les fonctions dans une application modulaire locale. Cette vue C4 de niveau conteneurs distingue le poste, l’application, le stockage et les dépendances externes.

**Figure 2 · Conteneurs et dépendances**

~~~mermaid
flowchart TD
 A["Poste"] --> B["Application modulaire"]
 B --> D["Dossier versionné"]
 B --> P["Contrôle des droits"]
 B --> S["Adaptateurs"]
 S --> U["SI interne"]
 S --> V["Services IA facultatifs"]
~~~

### À l’intérieur de l’application

| Fonction | État dont elle répond | Condition de refus |
|---|---|---|
| Coordination | Lot, tentative, réservation et échéance. | Version dépassée ou capacité insuffisante. |
| Preuves | Source, version, filiation et usage. | Périmètre ou droit inconnu. |
| Restitution | Avis, objections, projet et révision. | Réserve critique occultée ou audience non admise. |

Les adaptateurs traduisent les échanges. Les systèmes d’identité et les propriétaires des ressources conservent leurs pouvoirs de décision.

> **Arbitrage à réexaminer** — Une séparation en services devient pertinente si une frontière de confiance, une charge mesurée ou une exigence de disponibilité impose d’isoler une fonction.

*Repères · 11A à 11D · Contrats / 16G · ADR 16-01*


<a id="s6"></a>

## 05 · Choisir les expertises utiles

Le coordinateur propose un spécialiste lorsqu’une réponse peut changer l’avis. Une personne peut couvrir plusieurs profils si elle en a les compétences et si les exigences d’indépendance sont préservées.

| Profils | Question à instruire | Retour attendu |
|---|---|---|
| SOL et ENT | Comment réutiliser l’existant et où déroger aux standards ? | Variantes et écarts motivés. |
| DATA et DIST | Quelle version fait foi si des événements arrivent en retard ? | Filiation et règle de rapprochement. |
| IA et RESP | Le gain se maintient-il sur les exceptions ? | Résultats par segment et recours humain. |
| SEC et OPS | Que devient un accès retiré pendant une panne ? | Témoins opposés et critères de reprise. |
| AWS et FIN | Quel chemin cloud est admissible et à quel coût complet ? | Routes qualifiées, coûts et repli. |
| REX | Quelle observation invaliderait la proposition ? | Contre-exemple indépendant et test. |

### Une compétence peut servir plusieurs rôles

Les compétences du chapitre 15 couvrent le cadrage, les preuves, les remises et les flux (S01 à S04), les variantes et l’investigation (S05 et S06), l’évaluation, le coût et la contradiction (S07 à S09), puis la reprise, l’avis et la révision (S10 à S12).

> **Exemple de parallélisme** — IA vérifie les résultats de la campagne. DATA examine les droits sur les sources. REX reçoit un dossier neutre. Le coordinateur rassemble les trois retours en gardant chaque objection attribuée.

*Repères · 15A à 15D · Agents et compétences / 8C · Lots*


<a id="s7"></a>

## 06 · Déléguer et reprendre un lot

Le mandat précise qui peut faire quoi. Chaque tentative porte une identité et un plafond. Une absence d’accusé laisse l’effet incertain.

**Figure 3 · Traitement nominal et interruption**

~~~mermaid
sequenceDiagram
 participant A as Architecte
 participant C as Coordination
 participant E as Expert
 A->>C: Question et périmètre
 C->>C: Réserver le budget et vérifier les droits
 C->>E: Lot et pièces autorisées
 alt Retour recevable
 E-->>C: Avis et charge
 C-->>A: Synthèse et réserves
 else Absence de retour
 C-->>A: Suspension et rapprochement
 end
~~~

### Le cas de deux demandes concurrentes

Sur 20 minutes-personnes disponibles, deux lots demandent chacun 15 minutes indivisibles. L’arbitrage réserve 15 à un seul lot. Si celui-ci s’arrête après 6 minutes, les 9 restantes ne sont libérées qu’après confirmation. Le solde remonte à 14. Le second lot demeure en attente.

> **En cas de retour tardif** — Isoler le résultat. Vérifier l’auteur, la tentative, la révision et les droits. Rapprocher la consommation avant toute nouvelle tentative. Une relève L05 demande un nouvel examen de la délégation L21.

*Repères · 10A et 10B · Remises et engagements / 16C · Transitions*


<a id="s8"></a>

## 07 · Qualifier une preuve et ses usages

Une conclusion utile précise l’objet étudié, la période, la population et ce que sa source permet réellement d’établir.

| Source candidate | Ce qu’elle peut établir | Ce qu’il reste à démontrer |
|---|---|---|
| Procédure approuvée | Règle applicable à un réseau pour une période. | Comportement réel du portail. |
| Ticket et dépôt Git | Intention et logique d’une révision. | Version déployée et configuration active. |
| Attestation de livraison | Présence d’une version sur un périmètre. | Efficacité du correctif sur un cas précis. |
| Contrat Kafka | Sémantique et révision du message. | Consommation effective, retard et convergence. |
| Schéma Entra ID et OIDC | Chemin de connexion décrit. | Lecture par ressource et effet du retrait. |
| Observabilité | Constat borné par la fenêtre et la couverture. | Complétude, destinations et rétention. |

### Cas du portail documentaire

Un ticket fermé décrit une correction en r18. L’échec observé concerne r17. Une attestation ultérieure confirme r18 uniquement pour le réseau de détail. Elle permet de demander un nouveau constat sur ce réseau. Elle ne démontre rien sur la gestion privée.

### Filiation et mémoire

Conserver les références admissibles des sources et dérivés, leur version, la finalité et le responsable. Deux pages reproduisant la même clause comptent pour une seule origine. Une leçon partagée doit être expurgée et autorisée. Chaque mandat réexamine son applicabilité.

> **Point de vigilance** — Une recherche vide peut signifier un accès refusé, une couverture partielle ou une indisponibilité. Établir la cause avant de conclure à l’absence du document.

*Repères · 5H · Mémoire / 8D · Sources / 10A · Révocation*


<a id="s9"></a>

## 08 · Sécurité et retrait des droits

Pour chaque pièce, vérifier la grille de classification de l’entreprise, sa catégorie, sa criticité, les opérations admises, le destinataire, la durée et le chemin de secours.

**Figure 4 · Retrait et exposition tardive**

~~~mermaid
sequenceDiagram
 participant D as Autorité
 participant S as Service
 participant U as Usager
 participant R as Responsable
 Note over D: 10 h · Retrait effectif
 S->>U: 10 h 02 · Restitution
 D->>S: 10 h 05 · Notification reçue
 S->>R: Isoler les flux et alerter
 R->>S: Examiner les dérivés et la reprise
~~~

### Pourquoi les heures comptent

Dans le cas AC22, le retrait prend effet à 10 h. Une restitution a lieu à 10 h 02 et la notification arrive à 10 h 05. Conserver les trois instants. Dès réception, traiter une exposition suspectée, isoler les flux concernés et rechercher les dérivés. Un accusé de remise ne prouve pas l’ouverture.

| Actes proposés | Décision à distinguer |
|---|---|
| L02, L07 et L08 | Remise à un expert, contrôle de lecture et effet du retrait. |
| L10 et L15 | Autorisation d’une destination et admissibilité des traces. |
| L22, L24 et L28 | Choix d’architecture, acceptation du risque et autorisation de pilote. |

> **Incertitude résiduelle** — Un dérivé introuvable maintient la réserve. La continuité manuelle doit elle aussi respecter les permissions en vigueur.

*Repères · 5L · Autorités / 16B · Trace et remise / AC08 et AC22*


<a id="s10"></a>

## 09 · Comparer des architectures

Commencer par le geste à améliorer. Demander ce qui rendrait une solution plus complexe préférable à une correction locale.

| Besoin établi | Premier choix à examiner | Preuve avant extension |
|---|---|---|
| Appliquer une règle précise | P02 et P03, règles versionnées et source métier. | Fiabilité des champs et dates d’effet. |
| Retrouver un passage | P05, recherche lexicale filtrée, puis glossaire. | Passages présents mais manqués sur un jeu réservé avant P09 hybride. |
| Résumer des textes | Afficher les passages, puis étudier P12 avec citations. | Gain après relecture, fidélité, abstention et destinations autorisées. |
| Examiner plusieurs sources | P06, parcours à étapes déterminées. | Étapes réellement imprévisibles avant P16 en lecture seule. |
| Agir sur le SI | Conserver une décision humaine distincte. | Autorité, contrôles d’effet et reprise avant d’étudier P17. |

### Ordre de décision

1. Écarter le geste interdit. Suspendre la voie dont l’autorisation manque. Vérifier le repli séparément.

2. Comparer des populations et des versions compatibles. Exclure les erreurs éliminatoires puis examiner les seuils par segment.

3. Examiner la valeur, le coût complet, les délais, l’exploitation et la réversibilité. Faire instruire la meilleure objection.

4. Soumettre un choix, une étude ou un report. Toute recommandation inclut la preuve qui la ferait changer.

> **Cas de désaccord** — Si deux procédures semblent contradictoires, comparer réseau, produit et période avant de demander l’arbitrage du propriétaire. Un ordre de réception Kafka ne tranche pas la portée d’une règle métier.

*Repères · 7A · Options / 7B · Risques / 12 · Hypothèses*


<a id="s11"></a>

## 10 · Une exception change l’avis

Simulation en gestion de patrimoine. Les mêmes 240 demandes servent aux trois variantes. Les seuils pédagogiques sont 190 succès courants sur 200, 36 exceptions sur 40 et aucune omission critique.

| Variante initiale | Courants | Exceptions | Coût total | Verdict initial |
|---|---|---|---|---|
| A · Lexicale | 190/200 | 24/40 | 1 200 CAD | Exceptions insuffisantes |
| B · Hybride | 191/200 | 36/40 | 1 360 CAD | Étude ciblée |
| C · Synthèse citée | 194/200 | 38/40 | 1 300 CAD | Une omission critique |

### Jour 1 · Préparer l’étude

L’architecte propose A+, un glossaire ajouté au moteur lexical. A+ reste sans mesure. Le projet R1 recommande de le comparer à B et de vérifier les exceptions. C est écartée malgré ses 232 succès.

### Jour 2 · Recalculer après correction

Le relecteur requalifie un succès de B en échec non critique dans le groupe des exceptions. À 10 h, la pièce EX-17 est encore valable dans l’exercice. B descend à 35/40, soit 87,5 %. Le total atteint 226/240, soit 94,17 %. La moyenne ne lève pas la réserve.

La différence de coût entre B et A est de 160 CAD pour 12 succès nets supplémentaires. Les 13,33 CAD par gain net restent sous le plafond fictif de 15 CAD. Le seuil métier échoue néanmoins.

> **Projet de note au comité** — Reporter le choix du moteur. Confirmer le glossaire avec le métier et comparer A+ à B sur un jeu réservé. Dans la variante où EX-17 est présentée pour la première fois à 13 h, la pièce est expirée. Demander une attestation valide avant de conclure.

*Repères · 12 · SIM-12-01 / 13 · Sessions R1 et R2 / 17 · Exercice*


<a id="s12"></a>

## 11 · Corriger une synthèse déjà diffusée

Simulation Marchés des capitaux. La question est de reconstituer ce que l’équipe pouvait savoir au moment d’une diffusion, puis d’identifier ce qui doit être corrigé.

| Heure fictive | Information disponible | Action proposée |
|---|---|---|
| 08 h 55 | Indice à 102, contre 100 la veille. | Lier la valeur à l’édition de la source et à sa date de référence. |
| 09 h 00 | Note interne évoquant une hausse de 2 %. | Conserver la note diffusée et sa population destinataire admissible. |
| 09 h 10 | La source corrige la valeur de 08 h 55 à 99. | Calculer une baisse de 1 %. Revoir toutes les conclusions fondées sur la hausse. |

### Ce que l’Atelier prépare

Le changement du constat est de −3 points de pourcentage. L’architecte demande les versions des données et les droits de rediffusion. Le responsable éditorial identifie les graphiques, alertes et notes affectés. Les explications sans preuve sont retirées du projet.

### Ce qui reste sous autorité humaine

Le détenteur des droits vérifie les destinataires admissibles. Le responsable éditorial statue sur le rectificatif et les responsables métier réexaminent les décisions dépendantes. Le dossier ne déduit aucune autorisation d’envoi à partir de la correction.

> **Leçon candidate** — Distinguer l’heure de référence, l’heure de connaissance et l’heure de diffusion. Conserver la version initiale et rattacher la correction à son prédécesseur. Aucun ordre de marché ne fait partie de cet exercice.

*Repères · 9E · MC-01 / 10E · Contre-lecture / 8F · Révision*


<a id="s13"></a>

## 12 · AWS et gestion des modèles

AWS est le premier fournisseur cloud envisagé. La revue commence par les dépendances effectives, y compris celles des traces et des voies de secours.

| Inventaire documentaire | Groupes | Pratiques | Quand l’examiner |
|---|---|---|---|
| Fondations | 7 | 45 | Organisation et périmètres AWS |
| Charge AWS | 50 | 216 | Services de la solution considérée |
| Generative AI Lens | 29 | 51 | Génération ou synthèse envisagée |
| Agentic AI Lens | 40 | 146 | Investigation ou action déléguée |
| Total | 126 | 458 | Applicabilité à établir pour chaque mandat |

### Qualifier un modèle Bedrock

Décrire la tâche, les langues, le corpus et la classe des données. Identifier le fournisseur, le modèle, la version, le profil d’inférence, les destinations possibles et les traces. Examiner séparément le modèle secondaire et sa fenêtre de maintien. Rattacher l’évaluation à la version des consignes et des sources.

### Quand une dépendance change

Vérifier la portée de la modification avec 7F. Documenter les versions avant et après, les preuves encore valides et les contrôles à rejouer. Soumettre la qualification de version à L18 et les destinations à L10. Si le repli devient incertain, maintenir la seule voie indépendante autorisée.

> **Limite de l’inventaire** — Les 458 entrées et les 17 contrôles complémentaires internes ne constituent pas un score de conformité. Ce guide reprend le référentiel du ZIP, sans nouvelle vérification en ligne des publications ou capacités produit.

*Repères · 7C · Matrice AWS / 7F · Veille / 10C · Contrôles / 11F · Modèles*


<a id="s14"></a>

## 13 · Portabilité et configuration

L’information durable réside dans le dossier versionné. Lors d’un changement d’outil, le repreneur reconstruit le contexte à partir des références qu’il peut encore consulter.

| Environnement candidat | Usage proposé | Condition de qualification |
|---|---|---|
| Poste interne | Revue humaine sur pièces remises. | Dossier isolé et règles de conservation confirmées. |
| Claude Code | Préparer un avis délimité. | Vérifier contexte visible, instructions et destinations. |
| Copilot CLI ou IDE | Reprendre une analyse et réviser les livrables. | Examiner séparément terminal, éditeur et pièces ajoutées. |
| AWS AgentCore | Étudier une investigation durable. | Vérifier délégation, isolation, arrêt et rapprochement des retours. |

### Déploiement progressif

En local, un architecte peut examiner les pièces sans modèle. En hybride, le dossier reste interne et seuls des extraits admis peuvent emprunter un chemin qualifié. Une implantation AWS plus large suppose une analyse de restauration, des coûts et de la sortie du fournisseur.

### Ce qui peut être distribué

La méthode commune contient les playbooks et gabarits admissibles. Les paramètres d’entreprise désignent normes, autorités et destinations. Le mandat conserve ses preuves et ses décisions. Séparer aussi les exercices. L’archive cumulative inclut de l’historique de laboratoire et doit rester une archive de conception.

> **Changer de fournisseur** — Reprendre les contrats I01 à I12 et les preuves de service. Une destination, un outil MCP ou un modèle absent du profil qualifié reste indisponible. Un changement de fournisseur ne rétablit jamais un droit retiré.

*Repères · 11E et 11I · Environnements / 14 · Distribution*


<a id="s15"></a>

## 14 · Quatre décisions à arbitrer

Les quatre propositions ci-dessous structurent le premier périmètre. L’autorité L22 doit consigner séparément la portée et les objections de chaque décision.

| ADR | Choix proposé et conséquence | Motif de réexamen |
|---|---|---|
| 16-01 | Application modulaire locale. Une interruption peut toucher plusieurs fonctions. | Frontière de confiance ou objectif de disponibilité incompatible. |
| 16-02 | Dossier versionné comme référence de reprise. Reconstituer le contexte autorisé. | Une migration perd une preuve ou une réserve. |
| 16-03 | Séparer méthode, profil d’entreprise et mandat. Maintenir leurs compatibilités. | Une édition rend un contrat ou un dossier illisible. |
| 16-04 | Activer les compétences utiles à la demande. Justifier la composition de la revue. | Une comparaison démontre un avantage au travail simultané. |

### Le passage de R1 à R2

La transition TR26 vérifie le parent courant et la version d’état avant d’enregistrer ensemble la révision fille, le changement du pointeur et l’incrément de version. Le mandat reste actif. La proposition concurrente est conservée pour rapprochement. Aucune seconde R2 courante ne peut être publiée.

### Ce que les contrats rendent vérifiable

Le dictionnaire décrit 19 objets. Les 26 transitions concernent mandat, lot, tentative, réservation et décision. Les 12 interfaces logiques précisent qui transmet quoi, la réponse admise et le traitement d’un refus. Les choix de transport et de stockage restent ouverts.

> **Critère de cohérence** — Un accord sur une formulation ne signe aucun ADR. Un avis peut être recevable même si sa conclusion recommande de suspendre la solution.

*Repères · 16B à 16G · Dictionnaire, transitions, interfaces et ADR*


<a id="s16"></a>

## 15 · Qualifier avant de déployer

La première qualification vise une revue locale supervisée sur pièces synthétiques. La décision de développer le MVP devra préciser son responsable, son budget et ses conditions de sortie.

| Étape | Démonstration attendue | Motif d’arrêt |
|---|---|---|
| 1 · Revue sur table | Un lecteur indépendant reprend R1, examine EX-17 et formule son avis sans corrigé. | L’avis s’étend à une population ou une preuve non admise. |
| 2 · Arbitrage du design | Rejouer les écarts F01 à F07 et statuer sur les quatre ADR. | Une réserve sur les droits ou l’identité de version reste ouverte. |
| 3 · Futur MVP local | Après autorisation, vérifier les 18 cas locaux et conserver une preuve par verdict. | Exposition, double imputation ou décision attribuée à tort. |
| 4 · Extensions | Éprouver séparément les quatre cas AC15 à AC18 et les contrôles locaux concernés. | Destination, reprise ou dépendance non qualifiée. |

### Indicateurs à suivre

Rapporter les résolutions utiles par demande unique, les échecs par segment, les abstentions attendues et les réserves perdues. Mesurer le délai de bout en bout et le coût complet, reprises et relecture incluses. Un dénominateur nul donne un ratio indéfini. Des coûts inconnus restent inconnus.

> **Prochaine séance** — Utiliser le paquet Exercice_Reprise_17.zip avec un animateur. Remettre seulement les pièces du premier tour au relecteur. Garder ce guide et les corrigés hors de sa vue jusqu’au premier avis. La contre-revue historique 6E reste distincte.

*Repères · 16F et 16H · Acceptation / 17 · Registre de gel*


<a id="s17"></a>

## 16 · Retrouver les pièces de travail

Les chemins ci-dessous commencent dans le répertoire conception du ZIP cumulatif. Le numéro d’activité T01 à T17 oriente la lecture. X01 exige un mandat transversal distinct.

| Besoin | Fichier à ouvrir |
|---|---|
| Identifier la mission | 5M/Dossier_Directeur_5M.md |
| Choisir les playbooks | 9/Parcours_Consolide_9B.csv |
| Vérifier les responsabilités | 5L/Matrice_RACI_5L.csv |
| Comparer les variantes | 7A/Comparatif_Architectures_7A.csv |
| Revoir les risques | 7B/Catalogue_Risques_7B.csv |
| Sélectionner le livrable | 7E/Selection_Livrables_7E.csv |
| Qualifier les sources | 8D/Catalogue_Sources_8D.csv |
| Préparer une délégation | 11/Contrats_Echanges_11.csv |
| Rejouer les deux séances | 13/Simulation_Deux_Jours_13.html |
| Choisir les compétences | 15/Activation_Par_Activite_15.csv |
| Préparer la qualification | 16/Acceptation_16F.csv |
| Examiner les réserves | 17/Registre_Gel_17.csv |

### Les quatorze playbooks

PB-01 à PB-06 couvrent le besoin, la solution, les technologies, la recherche, la délégation et l’essai. PB-07 à PB-10 traitent la revue, les risques, le service et les références. PB-11 à PB-14 couvrent les incidents, la veille, la gouvernance et la capitalisation. En cas d’incident, ouvrir PB-11 en premier.

*Repères · 6C · Autorité documentaire / 7E · Gabarits / 9B · Parcours*

