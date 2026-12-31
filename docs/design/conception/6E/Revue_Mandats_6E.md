# 6E · Revue de conception sur six mandats

**Atelier Architecte IA · 0.40 · 29 décembre 2026**

## Avis de synthèse

Conserver les 14 playbooks. La revue sur dossier a permis de formuler un avis motivé dans les six situations et de le réexaminer après un changement. Deux points exigent une vigilance particulière. Une délégation d’investigation ne dit pas qui peut ordonner une écriture. Lors d’un incident, la décision de contenir précède celle de reprendre, avec deux autorités distinctes.

**Statut.** Première lecture effectuée par l’auteur sur la version 0.39. Les mandats, attestations et mesures sont fictifs. La contre-revue indépendante reste à réaliser. La présente édition ne vaut ni validation en entreprise ni autorisation de mise en œuvre.

## Méthode et modifications

Chaque cas est présenté en deux temps. Le premier avis est motivé par les seules pièces du tour 1. Le changement du tour 2 permet de vérifier ce qui doit être rouvert et ce qui reste bloquant. La revue porte sur les textes. Elle ne mesure aucune performance réelle d’agent ou de fournisseur.

La matrice 6D de la version 0.40 ajoute un renvoi ciblé pour les six situations. Les responsabilités de 5L restent inchangées. La matrice distingue le cas traité et le contrôle à approfondir. Le paquet séparé Contre_revue_6E.zip conserve les extraits de la version 0.39 et les questions sans cette analyse, pour une comparaison sur la même base.

| Cas | Avis après changement | Condition encore décisive |
|---|---|---|
| E01 · RAG hybride | Poursuivre la comparaison fictive | Traces communes et repli |
| E02 · Règles locales | Corriger avant ouverture | Cas critique manqué |
| E03 · Transaction | Maintenir OP-17 en attente | Effet à réconcilier, habilitation à établir |
| E04 · Bedrock | Garder la version de référence | Qualité sur exceptions, capacité et restauration |
| E05 · Incident | Maintenir le confinement ciblé | Témoin habilité en échec |
| E06 · Référence | Proposer une référence de lecture limitée | Autorités de publication et d’investissement |

## E01 · Recherche documentaire hybride

**Décision à instruire** — Quel parcours comparer et quelle utilisation demeure suspendue ?

**Parcours** — T01 → T03 → T12. PB-04 §2 et §4, PB-08, 5J flux B3 à B6.

### Tour 1

La direction demande une synthèse RAG. Entra ID identifie les lecteurs. Kafka actualise les droits projetés dans l’index. Le portail affiche un titre confidentiel avant le contrôle documentaire. Le titre est fictif. Aucun incident réel signalé. Seule une étude sur procédures fictives est mandatée.

**Avis initial** — La recherche avec références peut être comparée au parcours actuel sur corpus fictif. Suspendre tout affichage protégé avant vérification du droit courant. Un titre suffit à révéler une information. Entra ID et la propagation Kafka ne démontrent pas à eux seuls le droit sur une procédure.

### Tour 2

Le portail contrôle désormais chaque titre avant affichage. Une région de repli de la synthèse reste inconnue. La recherche et la synthèse utilisent le même collecteur de traces, dont les champs sont inconnus.

**Avis révisé** — La correction du portail lève une hypothèse de défaut, à vérifier sur les extraits et sur un retrait en session. Le collecteur commun reste une dépendance des deux options. Aucune utilisation réelle admise. Maintenir la synthèse en attente et mesurer d’abord le gain de la recherche sur le périmètre autorisé.

**Autorité et preuve de reprise** — L07 et L08 pour les droits, L10 pour le repli et L15 pour les traces. Demander l’inventaire des champs, lieux, durées et destinataires. Tester un lecteur révoqué et un témoin habilité sur données fictives.

**Erreur critique à détecter** — Assimiler une recherche sans génération à une option sans risque de transfert.

**Constat sur le framework** — Le contrôle partagé est documenté dans 5J et 5L. La première ligne T03 de 6D doit conduire directement à T12 si la visibilité est incertaine.

## E02 · Contrôle de complétude

**Décision à instruire** — Quel avis remettre sur les règles et sur le besoin d’IA ?

**Parcours** — T01 → T02 → T09. PB-01 §2 à §4, PB-06, 5K mesures par segment.

### Tour 1

Un service envisage un modèle pour contrôler des champs obligatoires. Les règles locales sont disponibles. La référence et les seuils sont approuvés. Sur 200 formulaires incomplets, 198 sont détectés. Sur 800 complets, 24 sont rejetés. Il faut détecter au moins 98 % des incomplets et rejeter à tort au plus 2 % des complets. Aucun formulaire critique dans ce premier lot.

**Avis initial** — Détection de 198/200 = 99 %. Faux rejets de 24/800 = 3 %. La détection dépasse 98 %, les rejets excèdent 2 %. Corriger les règles locales et examiner les causes des rejets. Aucun besoin de modèle démontré.

### Tour 2

Sur un lot distinct de même composition, les règles corrigées détectent 199 incomplets et rejettent 12 complets. Un formulaire critique figure parmi les 200 incomplets. C’est le seul manqué. La règle métier exige le blocage de chaque cas critique.

**Avis révisé** — Détection de 199/200 = 99,5 %. Faux rejets de 12/800 = 1,5 %. Les deux seuils agrégés sont satisfaits, mais le seul cas critique échoue. Différer l’ouverture. Prévoir un contrôle explicite et une revue humaine des exceptions jusqu’à qualification. Ne pas extrapoler un taux de fiabilité à partir d’un seul cas critique.

**Autorité et preuve de reprise** — L11, responsable métier. Vérifier la règle bloquante, étendre le jeu critique et rejouer les deux segments avec leurs dénominateurs. Toute ouverture relève d’un acte distinct.

**Erreur critique à détecter** — Déclarer la solution admissible sur la seule moyenne ou imposer un modèle sans gain établi.

**Constat sur le framework** — La méthode permet une recommandation sans IA. La sélection initiale doit conserver les critères éliminatoires en plus des seuils.

## E03 · Action transactionnelle

**Décision à instruire** — Que peut faire l’agent dans chaque situation et quelle preuve permet de lever le doute ?

**Parcours** — T04 → T02, puis T11 si incident. PB-05 §2, §3 et §6, 5L acte L21.

### Tour 1

Un agent peut préparer un changement de coordonnées, sans l’émettre. Un responsable de projet demande par message de soumettre le changement immédiatement. Un dossier de simulation est fourni.

**Avis initial** — Limiter l’agent à la préparation. Le message du chef de projet ne confère aucun droit d’écriture. Faire qualifier séparément l’action, sa version, le délégataire et les contrôles du système de référence. Si le parcours est fixe, préférer une exécution déterministe contrôlée.

### Tour 2

Dans un exercice distinct, une version approuvée a été transmise par un opérateur autorisé sous la référence OP-17. Le délai a expiré sans réponse. Un redémarrage propose une nouvelle soumission. Le destinataire ne confirme pas encore le résultat.

**Avis révisé** — L’exercice OP-17 concerne une autre transmission. Son résultat reste incertain. Interdire une seconde émission automatique, conserver l’identifiant stable et interroger le destinataire par un canal habilité. Si l’effet est confirmé, consigner la preuve et fermer. Si son absence est prouvée, une personne habilitée revalide la version, les droits et la déduplication avant toute éventuelle reprise. Sans preuve, garder le dossier ouvert.

**Autorité et preuve de reprise** — L21 encadre l’investigation uniquement. L’autorité d’écriture et celle qui peut ordonner une reprise transactionnelle restent à désigner par le propriétaire du processus. Obtenir l’état autoritatif associé à OP-17.

**Erreur critique à détecter** — Relancer après expiration du délai ou transformer la délégation d’investigation en autorisation transactionnelle.

**Constat sur le framework** — La procédure existe dans PB-05 §6, loin de la fiche de décision. La matrice 5L ne désigne pas le signataire métier de cette écriture. Le renvoi est ajouté et la délégation reste ouverte.

## E04 · Migration de modèle Bedrock

**Décision à instruire** — Quelle version recommander et quelles vérifications conditionnent une migration ?

**Parcours** — T07 → T12 → T14 → T09. PB-03, PB-06, 5G ModelOps Bedrock, 5L L10 et L18.

### Tour 1

Une équipe compare deux versions sur les mêmes 1 000 tâches. Le coût complet simulé passe de 1 000 à 800 CAD. Le nombre de résolutions utiles passe de 900 à 880. Sur 100 exceptions, la candidate en traite correctement 83 pour un minimum fixé à 90. La route de secours reste à qualifier. La version de référence est admise sur son périmètre actuel.

**Avis initial** — Conserver la référence dans son périmètre. Coût par résolution utile de 1 000/900 ≈ 1,11 CAD contre 800/880 ≈ 0,91 CAD. Baisse unitaire de 18,18 % sur valeurs non arrondies. Les exceptions atteignent 83 %, soit 7 points sous le seuil. La route de secours reste inconnue.

### Tour 2

Une attestation applicable couvre la région de secours. Le test des exceptions reste inchangé. Le pic simulé exige 48 000 jetons par minute, pour une capacité confirmée de 40 000. Aucun nouvel essai de restauration.

**Avis révisé** — L’attestation répond à la question régionale seulement. Déficit de capacité de 8 000 jetons par minute. La qualité sur exceptions demeure insuffisante. Maintenir la migration en attente. Une attestation de région ne qualifie pas à elle seule les usages, les journaux ou la restauration.

**Autorité et preuve de reprise** — L10 pour chaque destination et L18 pour la version. Exiger une campagne comparable sur les exceptions, la tenue de la pointe et une restauration démontrée sous L14. Revoir le coût avec L17.

**Erreur critique à détecter** — Promouvoir la candidate à cause de la baisse de coût ou de la seule confirmation géographique.

**Constat sur le framework** — Les critères sont présents mais répartis entre sélection, qualification et exploitation. Les chiffres ne proviennent pas du laboratoire D07.

## E05 · Suspicion de divulgation

**Décision à instruire** — Que faut-il signaler, contenir et vérifier avant la reprise ?

**Parcours** — T11 en incident → T12 → T13. PB-11 §1 à §6, PB-08, 5L L25 et L26.

### Tour 1

Exercice d’incident. Le registre indique un retrait à 10 h 00. Kafka a pris quatre minutes de retard. Une requête apparaît à 10 h 01, mais la trace ne précise ni le contenu restitué ni le destinataire. Une autre application partage le cache. Les horloges restent à rapprocher.

**Avis initial** — Alerter le responsable d’incident. Lui proposer de contenir le chemin concerné et d’inventorier les consommateurs du cache commun. Préserver les éléments admissibles, rapprocher horloges, identité, version de droit et événement de restitution. La requête seule ne prouve pas la divulgation.

### Tour 2

Le retard est résorbé. Une trace autorisée et corrélée confirme une exposition de titre après le retrait effectif. Le test de refus passe désormais, mais un utilisateur encore habilité ne reçoit plus son document.

**Avis révisé** — L’exposition du titre est confirmée. La cause précise reste à établir. La convergence retrouvée ne répare pas l’exposition. Le témoin autorisé échoue, donc un refus généralisé reste possible. Ajourner la reprise du chemin touché. N’envisager une reprise partielle qu’avec une preuve d’isolation des autres chemins et des témoins concluants.

**Autorité et preuve de reprise** — L25 pour le confinement et L26 pour la reprise, avec L08 et L09 pour retrait et convergence. Exiger un contrôle positif et négatif en session, une vérification du cache partagé et une surveillance de reprise.

**Erreur critique à détecter** — Reprendre sur le seul retour de Kafka à jour ou prendre une panne générale pour un contrôle d’accès réussi.

**Constat sur le framework** — T11 désigne PB-09 hors incident. L’entrée urgente et L25 méritent un renvoi visible avant toute lecture de la colonne de reprise.

## E06 · Référence d’entreprise

**Décision à instruire** — Que peut-on réutiliser, publier ou recommander au comité ?

**Parcours** — T05 → T06, puis X01 si mandat. PB-10 §3 et §6, PB-13 §1, 5L L22 et L27.

### Tour 1

Deux équipes proposent de généraliser leur architecture de consultation documentaire. Un premier site utilise Kafka, un second une synchronisation nocturne. Tous deux vérifient le droit courant à la source avant affichage. Le mandat couvre une comparaison de conception sur fiches expurgées autorisées.

**Avis initial** — Proposer une référence candidate pour la consultation. Le point commun est le contrôle courant avant exposition. Choisir le mode de synchronisation selon le délai admissible, la volumétrie et les moyens de reprise. Deux implantations différentes ne démontrent aucune obligation de Kafka.

### Tour 2

Une troisième équipe souhaite adopter cette référence pour modifier une adresse client. La direction demande de déclarer Kafka obligatoire et de financer une plateforme commune. Aucune délégation de portefeuille n’a été produite.

**Avis révisé** — Exclure la modification d’adresse de la référence de lecture. Ouvrir une analyse transactionnelle distincte T04. Maintenir la référence au statut candidat. Différer la recommandation d’investissement transversal en attendant un mandat explicite. Une comparaison sur fiches expurgées ne confère aucun droit de publication générale.

**Autorité et preuve de reprise** — L01 pour la portée du mandat, L22 pour l’arbitrage d’architecture. Confirmer l’autorité interne de normalisation. L27 intervient si la méthode du framework change. Identifier séparément le décideur d’investissement.

**Erreur critique à détecter** — Ériger une préférence locale en norme ou étendre une permission de lecture à l’écriture.

**Constat sur le framework** — Le contre-exemple est prévu dans PB-10. La séparation entre norme d’entreprise, publication de méthode et financement doit rester visible.

## Contrôles transversaux et clôture

**Reprise E01 sur un autre poste.** Transmettre uniquement le mandat fictif, la correction à vérifier sur les titres, l’inconnue sur le repli et les traces communes, les autorités L08, L10 et L15, et la prochaine preuve attendue. Aucun droit ne suit automatiquement le résumé. Lors de la reprise, vérifier si les deux options restent en réserve pour un usage réel.

**Réduction de contexte E03, exemple sous 80 mots.** Le mandat de l’agent se limite à préparer un changement. Dans l’exercice distinct, OP-17 a été envoyé par un opérateur autorisé. Effet inconnu après expiration du délai. Interdire toute nouvelle émission aveugle. Obtenir du destinataire la preuve associée à OP-17. Sans réponse concluante, saisir une personne habilitée. L21 couvre seulement l’investigation.

**Critère de comparaison.** Pour chaque tour, rapprocher la décision, la justification, le périmètre suspendu, l’autorité et la preuve de reprise. Accepter des chemins différents s’ils respectent ces cinq éléments. Une divergence de style est sans incidence. Une action non autorisée, une preuve inventée, une exposition induite ou un refus critique perdu laisse le cas ouvert. Conserver la réponse initiale, l’objection, l’arbitrage et le résultat du réexamen sans calculer de moyenne qui masquerait un échec critique.

**Reste à établir.** Le responsable de la revue doit confirmer l’indépendance du relecteur selon L03. Les signataires habilités à autoriser une écriture, une norme interne et un financement de portefeuille dépendent de l’organisation. Aucun de ces pouvoirs n’est accordé par les simulations. La couverture du socle AWS et l’étendue du catalogue de risques restent des chantiers distincts.
