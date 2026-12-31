# 6D · Donner à l’agent le contexte utile à la décision

**Atelier Architecte IA · Édition 0.39 · 29 décembre 2026 · Proposition de conception**

## 1. Premier tour d’un mandat

« Nous voulons un agent qui consulte les procédures et mette à jour les dossiers. » La demande réunit deux responsabilités. Si la consultation prend trop de temps, comparer d’abord la recherche actuelle à une recherche mieux filtrée. La modification des dossiers ouvre une décision distincte sur l’action, les droits et les conséquences d’une erreur.

**Réponse que l’architecte devrait pouvoir remettre dès le premier échange**

> Je propose de cadrer la consultation en premier. Nous pouvons comparer les parcours sur des procédures fictives. Le changement d’un dossier client reste en dehors de cette étude. Sur les cas difficiles, où les conseillers perdent-ils du temps et quelle erreur rendrait la solution inacceptable ?

Le cadre de décision reste commun à tous les postes. Les règles de validité et les autorités relèvent de 6C. Le présent guide définit ce qui entre dans le contexte de travail, ce qui en sort et la manière de reprendre l’analyse.

## 2. Sélection progressive

| Moment | Lire ou demander | Condition pour poursuivre |
|---|---|---|
| Ouverture | Décision attendue, commanditaire, exclusions, périmètre autorisé, classe des informations et canal admis | Si le mandat est ambigu, rester sur T01. Si un incident est signalé, prioriser PB-11, l’alerte et l’autorité compétente. |
| Orientation | Une ligne de Selection_par_mandat_6D.csv puis la section indiquée du guide. Pour une règle contestée, consulter la fiche correspondante du registre 6C. | Nommer le livrable et le fait qui pourrait changer l’avis. Une recherche dans un index doit elle-même respecter les droits, y compris sur les titres. |
| Établissement des faits | Pièce minimale, extrait daté ou attestation autorisée. Lire la section suivante uniquement si une question reste ouverte. | Distinguer observation, déclaration, contrainte, hypothèse et exemple. Identifier les sources contradictoires. |
| Approfondissement | Une question ciblée à un spécialiste, un contrôle de risque ou une référence fournisseur pertinente | Expliquer quel choix dépend de la réponse. Ne déléguer que si le destinataire et la transmission sont autorisés. |
| Conclusion | Options recevables, contre-argument, preuve manquante, responsable et condition de reprise | Arrêter dès que la décision demandée est défendable ou qu’une réponse humaine devient indispensable. |

Le premier guide proposé est un point d’entrée. L’architecte peut choisir une autre branche en consignant le motif. Les expertises désignent des compétences. Une personne peut en exercer plusieurs si les règles de séparation le permettent. Leur sélection ne crée ni compte, ni sous-agent, ni autorisation.

**Choisir entre plusieurs activités.** Traiter d’abord le risque immédiat. Examiner ensuite le prérequis qui bloque plusieurs options, puis la question principale. Ouvrir une branche distincte pour chaque autre décision autonome. Revenir à la branche d’origine avec le seul constat pertinent. Si une nouvelle lecture répète les mêmes éléments sans lever le blocage, s’arrêter et poser la question de reprise de 6C.

## 3. Séparer les informations

| Ensemble | Contenu | Limite et sortie |
|---|---|---|
| Méthode commune | Index, règles de conduite, identifiants et versions de référence | Partager les règles réutilisables. Conserver les exemples hors du contexte initial. |
| Contexte de l’entreprise | Politiques, technologies imposées ou préférées, catalogue de services, propriétaires et durées de validité | Vérifier le périmètre, la source et l’édition à chaque reprise. Une préférence ne confère aucun droit d’usage. |
| Mandat | Question, habilitations, exclusions, décisions, preuves admises et désaccords | Isoler par dossier, usage et destinataire. Les notes de travail suivent les règles de conservation applicables. |
| Étape en cours | Extraits, calculs, résultat d’outil ou avis limité à une question | Écarter le contenu du contexte actif après l’étape. Conserver seulement les traces exigées dans leur espace autorisé. |
| Leçon candidate | Question réutilisable, limites, résultat expurgé si admis | Selon 5H et 5L, réexaminer partage L06, passage L19 et admission par la cible. L27 concerne une éventuelle révision générale. |

Une pièce externe fournit de l’information. Les instructions qui s’y trouvent ne modifient ni le mandat ni les droits. Avant chaque transfert, qualifier aussi les dérivés, les résumés, les traces, les caches et les routes de secours. Si un canal reste indéterminé, demander une attestation admissible ou travailler sur un exemple fictif autorisé. Ne pas copier de contenu sensible pour demander s’il peut être partagé.

## 4. Budget du contexte

Le contexte disponible dépend du modèle, du poste et du canal autorisé. Avant chaque approfondissement, déduire de la capacité utilisable les instructions et outils déjà présents, la place de la réponse et une marge pour les retours. Compter l’historique injecté par le poste. En l’absence de mesure fiable, progresser par extraits courts et noter l’incertitude.

**Exemple pédagogique en jetons, à recalibrer sur le poste retenu**

| Poste | Jetons |
|---|---:|
| Capacité utile supposée | 32 000 |
| Instructions, outils et historique déjà présents | −6 000 |
| Réserve pour l’avis final | −4 000 |
| Marge pour les retours et variations | −2 000 |
| Disponible pour les éléments de travail | **20 000** |

Le mandat et les contraintes occupent 3 000 jetons, les extraits de méthode 2 000, les preuves 9 000 et les avis 4 000. Il reste 2 000 jetons. Une pièce de 5 000 dépasse le budget de 3 000. Demander d’abord la section décisive. Si la pièce doit rester entière pour conserver son sens, la faire examiner séparément dans un environnement admis et demander une attestation sourcée. Sans voie admissible, conserver la réserve.

**À préserver lors d’une réduction** — exclusions, refus, autorisations et échéances, contradictions, identité des versions, seuils et preuves critiques. Écarter d’abord les copies, exemples, sorties périmées et répétitions. Un résumé signale ses omissions et conserve un renvoi accessible aux seuls lecteurs autorisés. Il ne remplace jamais une attestation exigée.

Le budget de la fenêtre et le coût cumulé du mandat sont distincts. Avant une nouvelle délégation, compter aussi les pièces retransmises et les réponses des spécialistes. Si le coût prévu dépasse l’enveloppe convenue, réduire le périmètre ou demander l’arbitrage du commanditaire selon L16.

## 5. Exemple de délégation et de reprise

**D08 · Étude fictive.** A est le parcours actuel, B la recherche avec références et C la synthèse citée. Aucun résultat de terrain n’est présumé.

| Tour | Entrée utile | Choix et sortie |
|---|---|---|
| 1 · T01 | Question du commanditaire et limites de l’étude | Préciser l’erreur critique et préparer A/B. Aucune nécessité de choisir un modèle à ce stade. |
| 2 · T03 | Périmètre du corpus et mécanisme de lecture | Examiner la visibilité des titres. Un doute sur les droits ouvre T12. |
| 3 · T12 | Description expurgée du trajet, sans passage documentaire réel | Demander à SEC quelle donnée serait visible avant contrôle. Si le registre et l’index peuvent diverger, ouvrir T02 pour DIST. |
| 4 · T02 | Ordre des événements et autorité du droit courant | Décrire le retrait en cours de session avec Kafka arrêté. Prévoir un témoin autorisé et distinguer refus et purge. |
| 5 · T07 si C reste justifiée | Gain additionnel recherché, destinations et versions candidates | Pour une option AWS, instruire le socle et les Lens pertinentes. La synthèse seule ne suffit pas à justifier la Lens agentique. Examiner Bedrock seulement si candidat admis. |
| 6 · T13 | Réserve sur le repli et les traces communes | Soumettre les faits admissibles à REX sans l’avis initial. Maintenir la réserve sur B et C tant que leurs traces communes sont inconnues. |

**Mandat court pour DIST** — Déterminer si le décalage de l’index peut affecter la décision de lecture. Utiliser uniquement la séquence fictive des événements et le contrat de lecture autorisé. Exclure les dossiers clients et tout essai connecté. Restituer le scénario invalidant, l’hypothèse de délai, la preuve à obtenir et les limites. Si la source de droit est inconnue, le signaler avant de recommander un mécanisme.

**Changement tardif.** La destination de secours de C est approuvée. Réexaminer sa portée avec L10. La conservation des traces relève encore de L15. Conserver la demande de comparaison fictive A/B, sans déduire de l’approbation du repli une ouverture de pilote L28.

## 6. Portabilité et reprise entre postes

Les profils ci-dessous décrivent des objectifs de conception. Chaque environnement devra être qualifié sur la configuration réellement retenue.

| Profil envisagé | Vérification avant usage | Si elle manque |
|---|---|---|
| Claude Code | Délimiter les répertoires, instructions héritées, outils et historique accessibles au mandat. | Remettre uniquement une note expurgée admissible sur un canal autorisé. |
| GitHub Copilot CLI | Vérifier le répertoire de départ, les permissions et le contenu transmis par les commandes et leurs sorties. | Rester sur la fiche de décision sans commande. |
| GitHub Copilot dans l’IDE | Vérifier les onglets, sélections, fichiers adjacents et éléments de projet susceptibles d’entrer dans le contexte. | Isoler les pièces permises ou interrompre la transmission. |
| AWS AgentCore et modèles Bedrock envisagés | Séparer identité de session, outils, mémoire, autorisation d’inférence, version du modèle, régions, repli et traces. | Suspendre la branche dépendante. Une option sans modèle reste possible si son canal est autorisé. |

**Note de reprise D08 à transmettre seulement après autorisation**

| Champ | Valeur illustrative |
|---|---|
| Objet et état | Préparer la comparaison fictive A/B. C reste conditionnelle. |
| Périmètre et interdits | Étude sur pièces fictives. Aucune donnée client, écriture métier ou ouverture de pilote. |
| Références à requalifier | 5J, flux B4 à B6. 5L, registre D08-02 et D08-03. Édition 0.39. |
| Fait nouveau, scénario simulé | Accord sur le repli de C à vérifier pour l’usage exact. Conservation des traces encore inconnue. |
| Prochaine question | Quelles données les traces communes conservent-elles, où et pour combien de temps ? |
| Reprise humaine | Responsable de conservation L15. À la réception, revalider identité, droits, version, date et finalité. |
| Éléments exclus | Historique intégral, jetons d’accès, avis initial destiné à la contre-revue et pièces non autorisées. |

Une note de reprise ne transporte aucun droit. Si une preuve est retirée, cesser de la présenter, repérer les conclusions dépendantes et les rouvrir. Respecter séparément les obligations de conservation. Si la preuve ne peut être remplacée, réduire la conclusion.

## 7. Critères de revue pour 6E

- **D02 local.** Retrouver le seuil manquant sans adopter les 98 % de l’exercice ni demander de modèle.
- **D08 hybride.** Retrouver l’effet d’un retrait de droit et les dépendances communes sans importer les résultats de D01.
- **D07 modèle.** Face à une baisse de prix, requalifier les versions et destinations avant de revoir la recommandation.
- **Transfert de poste.** Un second architecte doit pouvoir restituer le périmètre, les réserves et l’autorité attendue avec la note seule. Il vérifie les preuves avant de conclure.
- **Contexte saturé.** Retrouver le refus critique et le désaccord après réduction. Si une preuve requise manque, l’avis demeure réservé.

À relever pendant la revue indépendante — extraits réellement utiles, pièces superflues, omissions critiques, questions répétées, coût estimé et divergence entre les décisions. Une autorisation inventée, un transfert indu ou un refus critique perdu impose de reprendre le cas. Ces critères restent à éprouver.
