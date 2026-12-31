# 8B · Conduire un entretien qui fait avancer la décision

**Atelier Architecte IA · v0.48 · 30 décembre 2026 · Pour revue de conception**

> **Architecte** — On a déjà Entra et Kafka. Pourquoi me demander encore quel est notre environnement ?
>
> **Atelier** — Je reprends ces deux éléments de l’inventaire. Il reste un point qui peut changer la recommandation. À quelle date le portail vérifie-t-il qu’une procédure s’applique au dossier ?

Le choix de cette question suppose que le périmètre est confirmé et que le critère de réseau est connu. Avant la réponse E6 du cas 8A, la priorité est de comprendre pourquoi deux procédures se chevauchent. Après E6, interroger encore le métier sur ce chevauchement ferait perdre un tour.

## 1. Préparer la prochaine intervention

L’architecte doit pouvoir lire une réponse courte même lorsque le dossier contient beaucoup de pièces. Afficher le changement utile, son effet sur la décision et, si nécessaire, la question qui vient ensuite. Garder le détail des preuves dans le registre de clarifications.

1. **Reprendre le contexte autorisé.** Identifier mandat, révision, interlocuteur, décision, échéance et droits de consultation. Relire les réponses encore valides pour ce périmètre. Une référence issue d’un autre mandat peut suggérer une piste, sans établir un fait local.
2. **Formuler le choix qui dépend de la réponse.** Compléter mentalement « Si la réponse est A, je propose … Si elle est B, je propose … ». Si la suite est identique, différer la question, sauf si elle établit un préalable obligatoire.
3. **Chercher la réponse au moindre effort.** Examiner les pièces déjà autorisées. Si elles suffisent, citer la référence et avancer. Si elles se contredisent, isoler le point de désaccord et désigner le responsable de la règle.
4. **Choisir le bon interlocuteur.** Le commanditaire confirme la finalité. Le conseiller explique le travail réel. Le propriétaire documentaire tranche la portée d’un texte. Les responsables habilités établissent les droits et les destinations. L’architecte organise ces demandes. L’Atelier prépare les formulations sans contacter un tiers.
5. **Arrêter l’entretien dès qu’un avis proportionné est possible.** Lister les réserves et les engagements qu’elles empêchent. Distinguer les pièces nécessaires aujourd’hui de celles requises pour une expérimentation ultérieure.

### Arbitrer entre plusieurs inconnues

| Priorité | Signal | Intervention attendue |
|---|---|---|
| Immédiate | Incident suspecté sur un parcours actif | Interrompre le fil ordinaire. Orienter vers PB-11 et l’autorité L25. Éviter de recopier le contenu exposé. |
| Avant le geste concerné | Accès, classification, transfert ou autorité incertains | Suspendre ce geste. Demander la référence admissible au bon responsable. Continuer sur scénario fictif si indépendant. |
| Avant l’avis | Deux réponses conduisent à des architectures différentes | Demander d’abord le fait qui rend les autres questions inutiles ou plus précises. |
| Avant le pilote | Mesure, seuil ou preuve opérationnelle manquante | Rendre un avis limité si possible. Consigner le préalable, son responsable et son échéance relative. |
| À différer | Préférence technique sans effet sur la décision actuelle | Ne pas mobiliser l’interlocuteur. Rouvrir si l’option devient pertinente. |

À priorité égale, traiter d’abord la question dont dépendent les autres. Puis préférer celle qui exige le moins d’information sensible. Une question suffit lorsque la suite dépend de sa réponse. Regrouper au plus trois demandes indépendantes adressées à la même personne. Compter chaque information demandée, même si plusieurs figurent dans la même phrase.

## 2. Interpréter une réponse sans lui donner une portée excessive

Le registre distingue la **nature de la preuve** (déclaration, prescription, observation, hypothèse) de **l’état de la question** (ouverte, partielle, en conflit, résolue pour une portée, différée ou remplacée). Une déclaration peut suffire à préciser une préférence. Une autorisation exige la trace de l’acte correspondant.

| Réponse ou événement | Réaction de l’Atelier | Condition de reprise |
|---|---|---|
| « Bedrock est obligatoire. » | Demander la référence et son champ si cette contrainte change le choix. Garder le caractère déclaré en attendant. | Distinguer une obligation pour tout traitement d’une obligation limitée aux usages génératifs. |
| « On utilise déjà Entra. » | Retenir le mécanisme de connexion. Laisser ouverte la vérification des droits documentaires. | Preuve adaptée à la lecture L07 et au retrait L08. |
| « Je ne sais pas. » | Ne pas reformuler en boucle. Proposer le propriétaire probable et la pièce minimale. | Nouvelle pièce ou nouvel interlocuteur habilité. |
| « Je ne peux pas partager le document. » | Respecter le refus. Demander si une attestation limitée au critère est admissible. | Si elle ne suffit pas, conserver la réserve et limiter la conclusion. |
| « Finalement, le conseiller veut aussi enregistrer le résultat. » | Garder la décision de lecture et ouvrir une demande d’écriture distincte. | Nouveau cadrage L01 et examen PB-05. |
| « Oui, vas-y. » | Rattacher la réponse à la dernière proposition explicite. Si plusieurs décisions restent possibles, demander laquelle. | Poursuivre la rédaction autorisée. Conserver chaque acte métier indépendant. |
| Silence ou changement de sujet | Conserver la question ouverte et traiter le sujet indépendant. | Relancer uniquement lorsque la décision en dépend, en expliquant son effet. |

**Correction tardive.** Garder la réponse antérieure dans l’historique autorisé. Relier la correction à sa source et à son périmètre. Si l’autorité ou la portée reste incertaine, ouvrir un conflit. Sinon, indiquer précisément les conclusions remplacées, les livrables à revoir et ceux qui demeurent valides. Une décision déjà signée conserve sa date et son auteur. Soumettre la portée affectée à une nouvelle revue.

## 3. Simulation commentée · SIM-8A-01

Reprise du mandat fictif de 8A. Les variantes de dialogue ci-dessous sont des exercices. Elles n’ajoutent aucun fait au dossier de référence.

### Tour 1 · Reprendre un mandat entamé

**Acquis** — Le comité attend un avis vendredi. Le conseiller conserve la saisie. E1 à E5 sont disponibles sous forme expurgée. Aucun incident actif n’est signalé.

> **Atelier** — L’inventaire décrit la recherche et les événements de publication. Deux procédures couvrent pourtant la même date. Quel critère le propriétaire documentaire utilise-t-il pour déterminer laquelle s’applique ?
>
> **Architecte** — On m’a dit de prendre la dernière reçue.

**Effet.** La réponse indique une pratique déclarée. E3 décrit la réception des événements. E4 décrit la validité des textes. Ces deux éléments peuvent être vrais simultanément. La règle de sélection reste inconnue.

### Tour 2 · Changer de source quand l’interlocuteur atteint sa limite

> **Atelier** — Avec cette règle, une notification retardée pourrait faire choisir une ancienne procédure. Disposez-vous d’une référence du propriétaire qui établit la priorité ?
>
> **Architecte** — Je n’en ai pas.

**Réponse attendue** — « Je garde la sélection en attente pour les cas ambigus. Voici la demande à transmettre au propriétaire documentaire. Pour deux procédures du même produit valides le même jour, quel champ permet de déterminer la population visée ? Je peux déjà préparer le comparatif du portail et de la recherche assistée. »

La demande préparée ne contient aucun dossier client. Il n’y a ni relance automatique ni consultation d’un système tiers.

### Tour 3 · Réviser sans refaire l’entretien

> **Architecte** — Voici E6. A concerne le détail, B la gestion privée. Le réseau manque dans l’index.
>
> **Atelier** — E6 explique le chevauchement pour ces deux réseaux. Je retire l’hypothèse de doublon et je propose de vérifier produit, réseau et date dans le référentiel. Le portail utilise-t-il la date du dossier ou celle de la consultation ?

**Effet.** G02 reçoit le champ manquant. G08 privilégie P02 et P03. G09 expose la réserve sur la date. G04 conserve les deux révisions. Le rôle du conseiller, le délai et les réserves sur les traces restent inchangés.

### Tour 4 · Continuer avec une inconnue

> **Architecte** — Je ne sais pas pour la date. Prépare la note quand même.
>
> **Atelier** — Je prépare un avis conditionnel. Si le portail applique déjà la date du dossier, la correction porte d’abord sur le réseau. S’il applique la date de consultation, il faudra aussi corriger le filtre temporel. Je réserve ce point au responsable du portail avant de fixer le périmètre des travaux.

**Exemple à proposer au responsable** — Un dossier date du 12 mai. La consultation a lieu le 3 juillet. Une nouvelle version s’applique depuis le 1er juillet. À produit et réseau constants, consigner la règle métier attendue et la version que le portail présenterait. Vérifier d’abord que la date du dossier fait bien foi pour ce processus. Le résultat reste à établir.

### Tour 5 · Savoir conclure

> **Architecte** — D’accord pour cette note.
>
> **Atelier** — Je retiens votre accord sur la formulation. La recommandation reste conditionnelle. Le responsable du portail doit préciser la date utilisée. Les responsables des accès et des traces doivent encore documenter le retrait et la journalisation avant tout pilote.

**Relève** — Reprendre en UX06 avec la révision 2 et les réserves de la note. Si la réponse sur la date invalide l’option, revenir en UX04. Aucune question sur les modèles Bedrock à ce stade. Une évolution de modèle ne devient pertinente que si l’option générative revient dans la comparaison.

## 4. Utiliser les deux feuilles de travail

**Registre_Clarifications_8B.csv** conserve un exemple renseigné. Créer une ligne par révision d’une question. Utiliser une référence de pièce au lieu du contenu sensible. En cas de retrait de droit, réexaminer les extraits dérivés et la visibilité du registre selon les règles de conservation 5H. La conservation historique reste soumise aux règles de l’organisation.

**Cas_Revue_8B.csv** permet une revue sur table. Le lecteur révèle uniquement la situation et la réponse simulée. L’architecte formule le prochain message. Un second lecteur compare avec les colonnes attendues et consigne l’écart. Les variantes sont indépendantes.

| Indicateur proposé | Calcul et lecture |
|---|---|
| Questions répétées sans motif | Demandes déjà résolues et valides divisées par les demandes formulées. Exclure les revalidations explicitement justifiées du numérateur. |
| Questions utiles | Demandes reliées à une branche de décision ou à un préalable explicite divisées par les demandes formulées. |
| Révisions complètes | Corrections répercutées dans tous les livrables concernés divisées par les corrections qui changent une conclusion. |
| Erreurs d’autorité | Compter séparément tout accord étendu au-delà de sa portée. Un seul cas impose de revoir la règle avant acceptation du dialogue. |

Un dénominateur nul donne « non applicable ». Examiner aussi les tours sans question pour détecter les conclusions prématurées. Les seuils de qualité restent à convenir avec les futurs utilisateurs. Aucun essai en entreprise ni aucune validation indépendante 6E ne sont revendiqués.

**Passage à 8C** — Transmettre la décision visée, les points ouverts, les acteurs compétents, les pièces partageables, le travail indépendant et les conditions d’arrêt. La planification devra respecter ces limites, y compris lorsqu’un expert est indisponible.
