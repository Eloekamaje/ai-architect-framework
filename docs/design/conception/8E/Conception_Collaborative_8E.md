# 8E · Concevoir et critiquer une architecture avec l’architecte

**Atelier Architecte IA · v0.51 · 30 décembre 2026 · Projet pour revue**

## Décision proposée au comité

Vérifier d’abord ce que fait la version du portail utilisée aujourd’hui. Si le réseau et la date permettent déjà de sélectionner la procédure applicable, conserver le portail sous réserve de la revue des droits et des traces. Sinon, étudier une correction ciblée du filtre. Réserver la recherche hybride aux difficultés de recherche démontrées et la synthèse aux difficultés de compréhension mesurées.

**SIM-8A-01 · Variante fictive de 8D.** La décision demandée porte sur le périmètre de l’étude. Aucun pilote, achat, déploiement ou changement de droits ne découle de cet avis.

## 1. Reconstruire l’existant sans combler les blancs

| Élément | Connaissance disponible | Limite qui change le dessin |
|---|---|---|
| Date métier | 8D · P01 impose la date du dossier pour le détail. P02 en est une copie. | Vérifier la règle de la gestion privée séparément. |
| Version | P05 rattache la fenêtre étudiée à r17. P06 relève un mauvais résultat dans un cas. | Le paramètre réellement utilisé et la cause restent inconnus. |
| Correction | P03 et P04 décrivent r18. | Une livraison actuelle et son efficacité demandent deux preuves distinctes. |
| Réseau et événements | E6 de 8A signale un champ manquant dans l’index. P07 décrit une notification. | Confirmer le champ sur la cible et le consommateur du flux avant de modifier Kafka. |
| Accès et traces | P08 à P10 laissent le retrait, la destination de secours et les usages ouverts. | Écarter tout transfert non qualifié et réserver le pilote. |

Le fichier **Vues_Architecture_8E.html** présente cinq vues hors ligne. La première décrit l’existant connu. Les quatre autres décrivent des propositions. Les cadres logiques ne constituent pas un inventaire de déploiement réel.

## 2. Animer la séance de conception

| Temps de travail | Intervention de l’architecte | Réponse attendue de l’Atelier |
|---|---|---|
| Délimiter | Corriger une hypothèse, confirmer une règle ou signaler une contrainte. | Montrer la source, la portée modifiée et les inconnues dans G02. |
| Comparer | Sélectionner les options à approfondir et indiquer le compromis acceptable. | Conserver la référence A et présenter les écarts en coût, risque et exploitation dans G08. |
| Dessiner | Demander une variante avec un composant existant, déplacé ou retiré. | Réviser uniquement les vues G05, flux et scénarios G07 concernés. |
| Contredire | Examiner les objections préparées séparément par REX selon 8C. | Montrer le cas qui invaliderait chaque choix et les réserves dans G06. |
| Décider | Confirmer l’avis qui sera présenté et identifier l’autorité. | Préparer G09 et le projet G04, sans assimiler une préférence à une approbation. |

Une révision porte un auteur, une date, le changement demandé, les preuves touchées, les vues à reprendre et les désaccords ouverts. Conserver la version précédente dans les limites de 5H. Si une nouvelle demande sort du mandat, revenir à UX01.

## 3. Comparer les architectures sur une base commune

- **A · Conserver.** Vérifier l’existant, y compris le comportement en cas de documents concurrents. Cette option peut éviter un investissement redondant.
- **B · Corriger localement.** Dans le portail, filtrer par produit, réseau et date métier. Confirmer la version à la source et le droit de lecture avant toute restitution. Ne créer un composant séparé que si une contrainte documentée le justifie.
- **C · Améliorer la recherche.** Ajouter une recherche hybride pour proposer des candidats si les synonymes font échouer B. L’index sert à retrouver des références. La sélection finale suit les règles de B.
- **D · Aider à comprendre.** Après sélection, proposer une synthèse citée de l’extrait autorisé dans Bedrock si le besoin le justifie. Comparer D à B sur le même document pour isoler l’effet de la génération. Évaluer C et D ensemble seulement après avoir mesuré leurs apports séparés.

La saisie reste humaine. Aucune option ne nécessite ici un agent capable d’écrire dans le dossier. Une demande d’action rouvre le cadrage et PB-05.

## 4. Réviser la cible après contradiction

> **Atelier, première proposition** — Pour accélérer la consultation, le portail pourrait rendre le dernier résultat indexé lorsque la source est indisponible.
>
> **Architecte** — Si le droit du conseiller a été retiré après la recherche, que garantit cet index ?
>
> **Atelier, révision proposée** — La preuve P08 ne permet pas d’établir le droit courant. Je retire cette solution de secours. L’ouverture exige une nouvelle vérification de la version et de la lecture. Si l’une est impossible, le portail n’affiche aucun contenu et indique le canal de support autorisé.

**Effet sur le dossier.** Les vues 02, 03 et 05 réservent l’index à la recherche de candidats. G06 conserve le risque de baisse de disponibilité. G07 ajoute le retrait entre deux gestes et la panne de la source. G08 doit estimer le délai additionnel et la charge sur le référentiel. Une procédure manuelle reste soumise aux habilitations applicables.

### Séquence détaillée de B

~~~mermaid
sequenceDiagram
    actor U as Conseiller
    participant P as Portail
    participant S as Source métier
    participant D as Contrôle de lecture
    U->>P: Produit, réseau, date
    P->>S: Vérifier les versions applicables
    alt Candidat unique et valide
        S-->>P: Référence et révision
        P->>D: Lecture de cette ressource
        alt Accord confirmé
            P-->>U: Référence autorisée
            U->>P: Ouvrir
            P->>S: Revalider la révision
            P->>D: Revalider le droit courant
            alt Même révision valide et droit confirmé
                P-->>U: Procédure applicable
            else Changement ou indisponibilité
                P-->>U: Arrêt sans extrait
            end
        else Refus ou statut inconnu
            P-->>U: Aucun contenu
        end
    else Ambiguïté ou source indisponible
        P-->>U: Clarification ou assistance
    end
~~~

Si le réseau manque, demander ce champ avant la recherche. Si deux versions subsistent pour un même réseau, solliciter le propriétaire documentaire. Ne pas révéler le titre d’une ressource inaccessible.

## 5. Éprouver les choix

| Objection simulée | Preuve ou scénario qui départage les options | Conséquence |
|---|---|---|
| SOL · La correction existe déjà. | Identifier la version en service et rejouer sur papier le cas du 12 mai consulté le 3 juillet. Exiger ensuite un constat autorisé sur la cible. | Si la procédure A de mai est retrouvée, vérifier aussi les autres segments avant de retirer B. |
| DATA et DIST · Un événement tardif réintroduit une version retirée. | Examiner une notification en retard et deux versions concurrentes. | Refuser la sélection automatique ambiguë et documenter la convergence L09. |
| SEC · Un droit expire entre recherche et ouverture. | Contrôler titre, extrait, cache et accès direct dans le scénario de retrait. | Toute divulgation écarte le parcours du pilote. |
| OPS · La vérification à la source dégrade le service. | Comparer délais de pointe, indisponibilité et volume de demandes manuelles. | Examiner L13 et L14 avant toute promesse de disponibilité. |
| FIN · Le résumé fait gagner du temps. | Inclure le temps de relecture, les erreurs, les reprises et la facturation par résolution correcte. | Reporter D si le gain net reste indémontré. |
| REX · Même réseau, même date, deux textes contradictoires. | Déterminer si une règle de préséance autorisée existe. | Sinon, maintenir l’abstention et rouvrir Q02 sur ce segment. |

**Mesure proposée.** Fixer avant comparaison les seuils métier par réseau et les critères éliminatoires avec les autorités. Utiliser les mêmes cas, droits, fenêtres et volumes. Pour A et B, mesurer la sélection correcte et l’abstention justifiée. Pour C, isoler les requêtes difficiles et mesurer le rappel des candidats autorisés. Pour D, vérifier chaque affirmation, chaque réserve obligatoire et le temps de compréhension avec relecture. Présenter séparément les erreurs critiques. Une moyenne favorable ne compense pas une divulgation.

Coût par résolution correcte = coût complet de la période divisé par le nombre de résolutions correctes. Inclure intégration amortie, exploitation, index, inférence, transferts, contrôle humain et reprises selon la variante. Sans succès le ratio est indéfini. Aucun tarif, gain ou score mesuré n’est disponible.

## 6. Revue AWS conditionnelle

Si D entre en étude, reprendre la matrice 7C et vérifier son actualité selon 7F. Le tableau donne un point de départ pour la revue complète applicable.

| Références internes 7C | Question dans ce mandat | Pièce demandée |
|---|---|---|
| SEC02, SEC03 | Quelle identité traite l’extrait et quels droits lui sont accordés ? | Matrice de droits par ressource et contrôle de retrait |
| SEC07, SEC08, SEC09 | Quels dérivés, copies, flux et destinations sont permis ? | Classification et cartographie du chemin principal et du repli |
| GENOPS01, GENOPS02 | Quelle régression impose de retirer une version ? | Fiche modèle Bedrock, version, profil, régions, corpus comparatif et critères de retrait |
| GENOPS03 | Comment expliquer une synthèse sans conserver un extrait interdit ? | Exemple expurgé avec références admissibles et durée de conservation |

La Lens agentique reste hors du périmètre de D tant que la fonction se limite à une synthèse sans délégation autonome. Si cette frontière change, réexaminer 7C, G12 et les plafonds cumulés. Si le modèle devient indisponible, revenir à la consultation B uniquement si elle reste autorisée et indépendante de la panne.

## 7. Avis à reprendre en 8F

**Décision demandée** — Autoriser l’étude comparative A et B, en commençant par la preuve de version. Différer C et D jusqu’à démonstration d’une difficulté résiduelle. Le responsable du portail porte Q03, le métier Q07 par réseau, les accès Q04 et l’exploitation avec la sécurité Q05.

**Réouverture** — Toute nouvelle version, modification de règle, destination ou preuve de retrait impose une revue des seules conclusions dépendantes. Distinguer L22 pour le choix d’architecture, L24 pour un risque résiduel identifié et L28 pour le pilote. Aucun de ces actes n’est acquis. La contre-revue ci-dessus est simulée et la validation indépendante 6E reste ouverte.
