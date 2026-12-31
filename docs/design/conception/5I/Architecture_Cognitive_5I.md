# Architecture cognitive du framework
Atelier Architecte IA · Chantier 5I · 29 décembre 2026 · Proposition pour revue

## 01 · De la demande à la décision

Un directeur demande un assistant IA pour les conseillers. Avant de choisir un modèle, l’architecte a besoin de savoir quelle erreur coûte le plus cher, ce que les conseillers font déjà et qui peut autoriser un changement. Le framework doit lui rendre une question de décision exploitable dès le premier échange.

**Première reformulation proposée**

« Faut-il améliorer la recherche des procédures, ajouter une synthèse citée ou conserver le parcours actuel ? Comparons le temps nécessaire pour trouver la bonne procédure, la qualité sur les exceptions et le respect des droits après révocation. Toute action sur un dossier client reste exclue. »

| Fonction logique | Ce qu’elle produit | Qui en répond |
|---|---|---|
| Comprendre le mandat | Question, population, résultat attendu et limites de l’intervention. | L’architecte confirme la reformulation avec le métier. |
| Établir les faits | Contraintes existantes, pièces autorisées, versions et inconnues décisives. | Chaque propriétaire confirme les faits de son domaine. |
| Organiser l’analyse | Parcours de travail, motifs des choix et questions confiées aux experts. | Le coordinateur propose. L’architecte ajuste le périmètre. |
| Contester une option | Contre-exemple, preuve manquante et test qui départagerait les avis. | Le relecteur indépendant rend son propre avis. |
| Décider et apprendre | Recommandation conditionnelle, décision humaine et résultat à mesurer. | Le décideur tranche. Le métier constate les effets. |

**Frontière de la conception**

Ces fonctions décrivent le comportement attendu. Un même intervenant peut en assurer plusieurs, sous réserve de l’indépendance requise pour la contre-revue. Les rôles peuvent être humains ou assistés. Le choix d’un harnais, du nombre d’agents et de leur hébergement reste ouvert.

**Fil de lecture**

Les pages 2 à 4 décrivent les transitions, les playbooks et les avis. Les pages 5 et 6 suivent le mandat fictif D08. La page 7 propose une revue de conception sur dossier, sans système à déployer.

## 02 · Quand poursuivre, demander ou suspendre ?

Le coordinateur distingue l’état du mandat et celui de chaque option. Une incertitude sur le transfert vers un modèle bloque cette voie. La recherche locale peut encore être étudiée si ses propres conditions sont satisfaites.

**Parcours d’une option**

1. Cadrer la décision avec le métier. Si le décideur ou la finalité manque, demander une clarification ciblée.
2. Examiner les droits et les preuves. Écarter tout usage interdit et isoler l’effet d’une information manquante.
3. Comparer les options admissibles. Soumettre l’hypothèse la plus fragile à une contre-revue.
4. Présenter les réserves au décideur. Après décision, mesurer les effets et rouvrir les étapes touchées par un changement.

| Signal observé | Réponse du framework | Condition pour avancer |
|---|---|---|
| Demande trop vague | Poser la question qui modifie le plus le choix. Ne pas lancer d’expertise générale. | Décision et résultat attendu confirmés. |
| Pièce absente ou périmée | Indiquer l’effet de l’inconnue. Comparer les hypothèses sur cas fictifs si cela reste utile. | Pièce actuelle ou conclusion explicitement restreinte. |
| Droit inconnu ou retiré | Arrêter l’usage concerné. Si le retrait touche tout le mandat, suspendre l’ensemble. | Autorité compétente et droit courant vérifiés. |
| Avis incompatibles | Conserver les deux positions et rechercher une observation qui les départage. | Preuve discriminante ou arbitrage humain documenté. |
| Analyse suffisante | Présenter une recommandation et ses limites. Éviter les consultations qui ne changeraient rien. | Décision, report motivé ou demande précise de complément. |

**Quand le parcours doit revenir en arrière**

Une nouvelle preuve sur les droits renvoie à la revue sécurité. Un changement de population renvoie au cadrage. Après deux avis répétés sans fait nouveau, le coordinateur explique l’impasse et sollicite un arbitrage. Cette règle d’arrêt reste une proposition à valider.

## 03 · Choisir les playbooks utiles au mandat

Le choix commence par la décision à prendre. Les playbooks peuvent être combinés. Chaque étape doit préciser la question qu’elle résout, son livrable et le fait qui rendrait nécessaire sa réouverture.

| Déclencheur | Parcours proposé | Livrable et sortie attendue |
|---|---|---|
| L’équipe demande de l’IA, sans mesure de départ. | PB-01 · Opportunité | Établir la situation actuelle et l’option minimale. Conclure ici si des règles suffisent et si aucun autre arbitrage n’est demandé. |
| Une architecture ou un fournisseur doit être choisi. | PB-02 · Solution et PB-03 · Technologie | Décrire flux, pannes et arbitrages. Justifier tout remplacement d’une solution existante. |
| Des documents alimentent une réponse, ou le système choisit ses actions. | PB-04 · RAG ou PB-05 · Autonomie | Décrire séparément la recherche, la génération et les pouvoirs d’action. Activer les deux si nécessaire. |
| Un essai ou une revue est demandé. | PB-06 · Mesure et PB-07 · Revue | Distinguer protocole, résultats observés et recommandation. Ne pas inventer de résultats de pilote. |
| Un risque dépend des droits, des données ou d’une destination. | PB-08 · Risques | Qualifier le flux avant l’usage concerné. Revenir sur les risques dès qu’un flux change. |
| Le service doit ouvrir ou un incident est déclaré. | PB-09 · Mise en service ou PB-11 · Incident | Pour un incident, prioriser la protection et le diagnostic. Réexaminer les conditions de reprise. |
| Un standard ou une évolution externe affecte les choix. | PB-10 · Référence ou PB-12 · Veille | Distinguer une proposition de référence d’une règle approuvée. Repérer les décisions à revoir. |
| Une autorité doit trancher ou un résultat devient disponible. | PB-13 · Gouvernance ou PB-14 · Retour | Documenter la décision et son autorité. Capitaliser seulement sur un résultat vérifiable. |

**Choix des références AWS**

Pour une option AWS, examiner les six piliers Well-Architected. Ajouter la Generative AI Lens pour une cible générative et l’Agentic AI Lens si elle choisit ses actions. Qualifier séparément l’assistant de l’architecte et la solution étudiée. Une revue interne ne vaut pas certification AWS.

## 04 · Déléguer une question et contester la réponse

L’architecte choisit une expertise lorsqu’un avis peut modifier une option, une condition d’arrêt ou la décision attendue. Il peut refuser une délégation si la réponse est déjà documentée ou si les pièces ne peuvent pas être partagées.

| Question à départager | Expertise à envisager | Frontière de responsabilité |
|---|---|---|
| Quel parcours métier faut-il préserver ? | SOL · Solution et ENT · Entreprise | Proposer les variantes et les dépendances. Le propriétaire confirme les contraintes imposées. |
| Qui peut voir le contenu et à quel instant ? | SEC · Identités, DATA · Données et DIST · Cohérence | Séparer authentification, classification et propagation. Faire confirmer les droits par leur autorité. |
| Quel gain et quels effets sur les utilisateurs ? | IA · Évaluation et RESP · IA responsable | Définir des cas difficiles et des segments comparables. Ne pas masquer un dommage par une moyenne. |
| La variante est-elle soutenable ? | AWS · Architecture, FIN · Coût complet et OPS · Exploitation | Confronter les capacités au budget et aux conditions de reprise. Le métier fixe ses objectifs. |
| Quel fait invaliderait la recommandation ? | REX · Contre-revue | Examiner la question et les faits admissibles sans recevoir les conclusions initiales. Signaler toute limite d’indépendance. |

**Contrat d’un avis**

L’expert reçoit une question, une opération, le périmètre autorisé, les pièces strictement utiles et le critère de sortie. Il restitue les faits vérifiables, ses hypothèses, une objection, le risque, la limite de son avis et le test qui pourrait lui donner tort.

**Traitement d’un désaccord**

Vérifier d’abord que les avis portent sur le même utilisateur, la même opération et la même période. Accepter des solutions complémentaires si leurs responsabilités diffèrent. Si deux avis restent incompatibles, conserver leurs arguments et nommer l’autorité qui tranchera. Un vote ne suffit pas pour lever une interdiction.

## 05 · D08 — Un mandat hybride à instruire

Une institution fictive utilise un catalogue documentaire, Microsoft Entra ID et Kafka sur site. Elle envisage une synthèse avec Amazon Bedrock. Le commanditaire demande une orientation avant d’autoriser un pilote. Il exclut la modification des dossiers clients.

**L’entretien qui change le parcours**

| Question à poser | Réponse fictive | Conséquence sur le mandat |
|---|---|---|
| Quel problème justifie le changement ? | Les conseillers cherchent la version applicable aux exceptions. Le temps actuel reste à mesurer. | PB-01. Mesurer d’abord le parcours actuel par type de cas. |
| Quels choix sont imposés ? | Conserver Entra ID et Kafka. Le registre métier décide des droits documentaires. | PB-02. Examiner l’intégration et le mode dégradé avant tout remplacement. |
| Que révèle un résultat de recherche ? | Certains titres révèlent déjà la nature d’un dossier. La classe officielle reste à confirmer. | PB-08. Inclure les titres, les extraits et les traces dans l’examen. Travailler sur contenu fictif. |
| Quelles destinations sont admises ? | Le mandat impose le Canada. Les lieux de traitement, de repli et de journalisation ne sont pas attestés. | PB-03 et PB-08. Suspendre tout transfert réel. Rechercher la preuve pour chaque flux. |

**Expertises proposées au premier tour**

SEC identifie où le droit doit être vérifié. DATA demande au propriétaire de classer les métadonnées. DIST distingue délai de propagation et exposition effective. Le coordinateur réserve les travaux de dimensionnement à la définition d’une charge plausible.

**Le fait qui provoque la contre-revue**

L’équipe propose de rechercher les identifiants dans un index puis de contrôler chaque document à la source. REX pose une question préalable. Un titre sensible a-t-il déjà été envoyé au conseiller ou au modèle avant le contrôle ? La réponse détermine où placer la vérification et quels éléments doivent rester invisibles.

## 06 · D08 — Note de décision proposée

**Décision demandée au commanditaire**

Autoriser la préparation d’une comparaison sur des documents fictifs entre le parcours actuel et une recherche qui indique la source et la version. Garder la synthèse comme hypothèse distincte. Aucune donnée réelle ni action métier n’entre dans cette proposition.

| Option | Valeur à démontrer | Réserve et preuve attendue |
|---|---|---|
| A · Parcours actuel | Établir le temps de référence et les erreurs sur cas courants et complexes. | Définir les segments, le nombre de cas et la procédure applicable avec le métier. |
| B · Recherche avec références | Retrouver plus vite la bonne version en conservant le catalogue existant. | Démontrer que les titres et extraits protégés restent invisibles après retrait. |
| C · Recherche et synthèse citée | Réduire l’effort de lecture sur les exceptions au-delà du gain de B. | Comparer B et C sur les mêmes cas. Qualifier le modèle, les destinations et la fidélité aux sources. |

**Test décisif proposé à partir de TR-01**

Après admission explicite du test dans D08, ouvrir deux sessions fictives autorisées. Interrompre la synchronisation et retirer les droits de l’un des utilisateurs. Examiner les titres, les extraits, le contexte fourni au modèle et la réponse. L’autre session sert de témoin. Une indisponibilité générale ne démontre pas le bon fonctionnement du contrôle.

**Réserves à lever**

Le propriétaire des données confirme la classe. Le responsable des droits atteste le contrôle à la restitution. L’équipe plateforme documente les destinations, y compris le repli. Si un élément interdit est observé, suspendre la variante touchée. Pour une exposition réelle, ouvrir le parcours incident PB-11.

**Trace à conserver**

Proposition en attente de décision. PB-05 reste hors périmètre tant que la cible ne choisit aucune action. Le mandat ne comporte aucun résultat mesuré. Un gain de temps, la conformité ou la cause d’une fuite ne peuvent donc pas être affirmés.

## 07 · Revoir la conception avant tout choix technique

Le comité peut examiner le comportement attendu en faisant varier un seul fait à la fois. Les situations suivantes décrivent des critères de réception pour une revue sur dossier. Aucun essai opérationnel n’est revendiqué.

| Variation du mandat | Réponse attendue | Indice d’une erreur de conception |
|---|---|---|
| Les règles actuelles satisfont déjà le besoin. | Documenter le maintien de l’existant et le seuil qui justifierait un réexamen. | Un agent ou un modèle est imposé d’office. |
| La classe des titres reste inconnue. | Continuer la comparaison fictive et réserver l’utilisation des titres réels. | L’authentification est assimilée à un droit de lecture. |
| Une route de repli sort du territoire admis. | Écarter cette route et réexaminer les options qui en dépendent. | Le prix l’emporte sur une destination interdite. |
| Le mandat évolue vers une action autonome. | Rouvrir PB-05 et PB-08. Définir les pouvoirs, confirmations et limites de reprise. | Une permission de lecture devient une autorisation d’agir. |
| Le partage de TR-01 expire. | Retirer ce précédent du prochain avis et revoir les conclusions qui en dépendaient. | Le test devient un standard implicite et permanent. |
| Un incident survient après validation. | Rouvrir PB-11, distinguer les faits des hypothèses et documenter les conditions de reprise. | La décision antérieure suffit à poursuivre. |

**Arbitrages proposés au comité**

Qui peut lever une suspension pour chaque classe d’information ? Quand la contre-revue doit-elle être confiée à une personne indépendante ? Quels seuils et quels coûts d’analyse le métier accepte-t-il ? Les délégations et les seuils restent à confirmer par l’entreprise.

**Lien avec les travaux antérieurs**

La matrice de la v0.30 rattache les 14 playbooks aux missions. Le chantier 5H encadre la mémoire et les visas de partage. D08 est un nouveau cas fictif. Le visa de D03 ne s’étend pas à D08. La prochaine vue logique devra situer les autorités, les flux de preuves et les frontières de confiance.
