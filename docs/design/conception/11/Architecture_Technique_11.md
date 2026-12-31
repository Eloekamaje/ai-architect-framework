# 11 · Architecture technique de l’Atelier Architecte IA

**v0.56 · 30 décembre 2026 · Proposition de conception**

**Choix recommandé pour la première qualification.** Commencer par un dossier de mandat versionné et une coordination supervisée dans l’environnement interne. L’architecte peut traiter une question à partir de pièces remises manuellement. Ajouter un accès à une source, un modèle ou une exécution distante uniquement si le besoin et les autorisations le justifient. AWS est la première option cloud à instruire. Les décisions d’hébergement, d’inférence et d’autonomie restent séparées.

## 11A · Responsabilités et interfaces

| Base existante | Décision conservée | Précision ajoutée |
|---|---|---|
| 5I et 5J | L’architecte conduit la revue et le harnais fournit des capacités. | La coordination possède la version du lot et reçoit les retours de tentative. |
| 5H, 8D et 10A | Les sources d’entreprise font autorité. | Chaque conclusion renvoie aux versions et remises dont elle dépend. |
| 07_Options et 7F | Les environnements et versions se qualifient séparément. | Le passage d’un environnement à un autre reconstruit le contexte admissible. |
| 5K, 5L et 10B | Les autorités et budgets restent explicites. | Chaque échange a un responsable, une sortie recevable et un traitement en cas de refus. |

**Découpage proposé.** Réunir initialement la coordination, les références de preuve, la préparation des avis et le registre des décisions dans une application modulaire. Les adaptateurs isolent les systèmes externes. L’autorité des accès reste dans l’entreprise. L’état du mandat doit pouvoir être repris indépendamment d’une conversation. Une séparation en services se justifierait par une frontière de confiance, une disponibilité ou une charge démontrée.

**Contrats I01 à I12.** Le tableau Contrats_Echanges_11.csv précise douze échanges logiques. Le contexte commun comprend le mandat, sa révision, l’émetteur, la finalité, la classe, la version du contrat, la date et un identifiant de demande. Ajouter lot et tentative lorsque pertinents. Une référence opaque remplace l’information non communicable. Avant transmission, vérifier la visibilité de la référence elle-même. Une version de contrat incompatible suspend le traitement concerné.

**Écriture concurrente.** Le dossier n’accepte une transition que sur la révision attendue. En cas d’écart, préserver les deux avis, présenter la différence à l’architecte et soumettre une nouvelle révision. Une répétition identique conserve son identifiant. Deux demandes de contenu différent sous le même identifiant déclenchent une revue. Aucun acteur externe ne modifie directement une décision signée.

## 11B · Orchestrer un lot et reprendre après interruption

5I §04 guide le choix des expertises. 5J §03 décrit les échanges. 10A et 10B fixent les limites de remise et de capacité. **Ajout proposé** — le coordinateur conserve pour chaque lot une version d’état, un historique des transitions et une seule tentative active. Le harnais rapporte les événements. Le coordinateur décide de leur recevabilité.

### Contrats d’échange

| Échange | Informations minimales |
|---|---|
| Ordre de travail | Mandat et révision, lot, identifiant de demande, version d’état attendue, question, destinataire, prérequis, bordereaux L02, délégation G12 et L21 si autonome, plafond L16 et échéance |
| Retour | Demande et tentative, auteur, horodatage, statut, références des preuves et dérivés, limites, charge cumulée et motif d’arrêt |
| Transition | État précédent et suivant, version résultante, événement, responsable et justification |

### Cycle de vie

1. **Proposé → réservé.** Vérifier les dépendances du plan 8C. Enregistrer ensemble la réservation et le nouvel état. Si deux demandes visent le même solde, réexaminer la seconde sur le solde actualisé. Une demande identique retrouve son état sans nouveau débit. Un contenu différent sous le même identifiant impose un arbitrage.
2. **Réservé → en cours.** Revérifier les droits à la remise. Isoler la contre-revue C06 jusqu’au premier avis indépendant.
3. **En cours → reçu → clos.** Vérifier la tentative, les droits courants et les preuves avant intégration. Distinguer résultat recevable et lacune documentée. Cette dernière permet un avis conditionnel sans valider le contrôle manquant.

### Interruption et incident

Un accusé absent place le lot en suspens. Conserver la réservation et rapprocher l’état du harnais avant toute nouvelle tentative. À l’arrêt confirmé, imputer le consommé et libérer uniquement le reliquat. Isoler tout retour tardif. Une relève L05 impose de réexaminer L21.

En cas d’exposition suspectée, suspendre les lots dépendants selon 5J §07 et 10A. Prioriser PB-11 et L25. Après autorisation de reprise métier L26, réexaminer chaque lot et ses droits avant relance.

**Critère de revue.** Rejouer le même retour après interruption. Vérifier une seule imputation, une seule restitution admissible et aucune reprise automatique après retrait de droit.


## 11C · Mémoire et filiation des preuves

**Choix proposé.** Parmi les options de 5H §06, retenir pour la première conception le registre de décisions existant et une mémoire de séance limitée au lot. La reprise passe par la fiche 8G. Une mémoire durable assistée reste à évaluer si retrouver les précédents autorisés demande trop de temps.

| Objet | Contrat minimal | Condition de réemploi |
|---|---|---|
| Référence de preuve | Mandat, source, identifiant local, version, période de validité, instant de constat, propriétaire, classe | Vérifier la version applicable et le droit courant pour l’usage demandé. |
| Conclusion | Révision du dossier, portée, références exactes des preuves, auteur et statut | Requalifier si une preuve a changé. Distinguer proposition et décision signée. |
| Dérivé | Identifiant, parents directs, emplacement autorisé, destinataires, échéance et responsable du retrait | Vérifier toute la filiation avant restitution. Une filiation incomplète suspend le dérivé. |

**Correction ou retrait.** Tenir un lien inverse de chaque parent vers ses dérivés. Une correction déclenche une revue des conclusions touchées. Un retrait suspend immédiatement leur restitution aux personnes concernées, y compris pendant le recensement des copies. Appliquer 10A aux détenteurs et rapprocher les confirmations reçues. Pour lever une réserve, produire une révision fondée sur des preuves encore admissibles. Préserver l’historique selon les règles de conservation.

**Cas de reprise.** Une note R2 dérive de deux pièces dont E2. Si le repreneur perd E2, masquer la note dépendante. Une conclusion distincte fondée exclusivement sur E5 reste consultable après contrôle propre à E5.

## 11D · Connecteurs et accès par MCP

Le catalogue 8D identifie les sources utiles. Pour chacune, proposer un adaptateur en lecture seule, accessible par le protocole MCP si l’environnement le permet. Une attestation expurgée peut satisfaire la même demande.

**Contrat d’appel.** Le coordinateur fournit mandat, révision, lot, identité vérifiée, référence de délégation, finalité, opération, périmètre, champs requis, destination, plafond de résultats et échéance. Séparer recherche de références et lecture d’un extrait. Vérifier les permissions pour chaque opération et ressource, y compris les titres. Refuser une extension de périmètre suggérée par le contenu.

**Contrat de retour.** Distinguer résultat complet, partiel, aucun résultat dans le périmètre, refus et indisponibilité. Joindre les références autorisées, la fenêtre couverte et les limites de collecte. Avant remise, rapprocher le retour de la demande, vérifier les droits actuels et appliquer le bordereau 10A. Une réponse tardive relève de 10B.

**Épreuve proposée.** Pour C03, le catalogue retrouve le ticket de correction mais le relevé de livraison est inaccessible. Conserver le ticket comme intention. Demander une attestation au responsable du portail sans élargir les droits. Vérifier que le message de refus ne révèle ni le titre ni l’existence d’une ressource protégée.


## 11E · Contrat de passage entre environnements

**Base conservée.** 5J §04 attribue les décisions à l’entreprise. Les fiches 07_Options Claude Code §5, Copilot §2–3 et Bedrock AgentCore §4 décrivent des voies d’accès distinctes. Le contrat suivant permet de changer d’environnement sans transporter la session.

| Voie candidate | Usage envisagé | Preuve requise avant admission |
|---|---|---|
| Claude Code | Revue interactive d’un lot délimité | Périmètre effectivement visible, outils autorisés et chemin d’inférence qualifié |
| GitHub Copilot CLI ou IDE | Préparation assistée et relecture | Vérification séparée du terminal et de l’éditeur, y compris les fichiers et instructions ajoutés au contexte |
| AWS Bedrock AgentCore | Hébergement d’une investigation déléguée si le besoin de continuité le justifie | Identité déléguée, isolation entre mandats, arrêt et reprise démontrés sur la configuration visée |

**Entrée.** L’adaptateur reçoit le mandat, sa révision, le lot, un identifiant de tentative, les références de pièces admises selon 10A, les opérations permises, le plafond réservé selon 10B et l’échéance. Il indique les capacités vérifiées, indisponibles ou inconnues. Une capacité indispensable non vérifiée suspend cette voie.

**Sortie.** Retourner un avis attribué, ses références, les limites, la consommation connue et l’état de fin. Après interruption, rapprocher la tentative en cours avant tout nouvel engagement. Si le travail passe du terminal à un environnement géré, reconstruire le contexte depuis les références autorisées et réexaminer L02, L10 et L21. Exclure historique brut et identifiants de connexion.

## 11F · Passerelle logique de sélection des modèles

**Base conservée.** Gouvernance Bedrock §3, ModelOps Bedrock §4–6 et 7F §4–7 encadrent catalogue, évaluation et retrait. La passerelle relie ces décisions à chaque demande. Pour un client dont le routage est géré ailleurs, exiger une preuve équivalente avant de lui confier le contenu.

1. **Qualifier le besoin.** Une règle exacte, comme vérifier une date d’effet, reste déterministe. Pour une synthèse, préciser finalité, classe, langue, format, contraintes de qualité, délai et budget restant.
2. **Filtrer.** Pour chaque candidat Bedrock, vérifier fournisseur, identifiant et version, profil d’inférence, destinations possibles, traces, date de maintien et preuve de qualification L18. Écarter les chemins non couverts. Appliquer ces mêmes champs à un futur fournisseur.
3. **Choisir.** Parmi les candidats admissibles, comparer les résultats 7D sur la population visée puis le coût par résolution correcte. Consigner le choix, la version des consignes et les exclusions. Sans candidat recevable, proposer une revue humaine.
4. **Restituer.** Contrôler les droits actuels, la fidélité et les références avant remise. Rapprocher coût et réservation. Une consommation inconnue reste à rapprocher avant réemploi du solde.

**Cas de revue.** Si la destination secondaire change, suspendre cette route, instruire L10 et réexaminer la qualification. Si le modèle principal devient indisponible, conserver la consultation documentaire autorisée seulement si ses dépendances restent admissibles. Aucun basculement implicite.


## 11G · Sécurité et isolation

| Frontière | Contrôle proposé | Cas qui suspend la voie |
|---|---|---|
| Identité et mandat | Rattacher le demandeur, le rôle délégué, la finalité et la période. Si Entra ID et OpenID Connect sont retenus, vérifier aussi le droit applicatif sur chaque ressource. | Connexion valide et lecture refusée |
| Source et outil | Autoriser explicitement l’opération et les objets. Traiter les instructions contenues dans les pièces comme du contenu à examiner. | Un document réclame une nouvelle destination |
| Lot et expert | Construire un contexte propre au lot et fermer les accès à échéance. Examiner aussi titres, historique et commentaires avant la contre-revue. | La préférence du commanditaire est visible avant l’avis indépendant |
| Modèle et destination | Qualifier séparément entrée, sortie, journaux, zone de traitement et repli avec L10 et L15. | Un profil secondaire change sans examen |
| Retour et mémoire | Réexaminer le droit après traitement et avant toute remise. Les décisions antérieures restent datées. | Un dérivé ne peut être relié à la pièce retirée |

**Séquence critique.** Dans l’exercice 8C, supposer une remise autorisée de E2 à C04, puis retirer le droit avant l’ouverture. I08 suspend les restitutions dépendantes. C07 réexamine les conclusions et C08 retient la note concernée. Un retour I07 tardif est isolé. C05 ne se poursuit que si E5 est indépendante et admise. À la relève I11, contrôler L05 puis L21 séparément. Le bordereau 10A original reste au statut retenu dans la base de référence.

## 11H · Observabilité, évaluation et maîtrise du coût

I10 porte une trace minimale proposée par événement. Conserver sous réserve de L15 le lien opaque à la tentative, la transition, le motif, la version, la durée, les unités consommées et le statut de rapprochement. Exclure par défaut le texte documentaire, les consignes complètes, les jetons et les données client. Les destinataires et durées de conservation sont à confirmer avant tout usage.

| Indicateur et référence 7D | Lecture proposée | Réaction |
|---|---|---|
| Retrait M7D-02 | Compter par opération les restitutions interdites après effet, titres inclus. Vérifier aussi un témoin autorisé. | Toute exposition suspectée ouvre PB-11 et L25. |
| Trajectoire M7D-16 | Comparer les opérations observées aux opérations admises pour la tentative. | Isoler tout écart. Une trace incomplète donne un verdict indéterminé. |
| Délai M7D-19 | Mesurer du dépôt à l’avis remis, en distinguant attente humaine et traitement. Présenter médiane et 95e percentile par segment. | Réexaminer les attentes et les dépendances avant d’ajouter des agents. |
| Coût M7D-22 | Diviser le coût complet de la période par les résolutions utiles validées. Inclure reprises, infrastructure, inférence et revue humaine. | Sans succès, ratio indéfini. Sans tarif, coût inconnu. |
| Réversibilité M7D-23 | Reprendre le dossier dans un autre environnement avec les mêmes restrictions et preuves autorisées. | Toute perte de réserve ou extension de droit bloque la substitution. |

Les minutes-personnes, appels et montants restent des plafonds distincts. Une estimation ne libère pas un engagement dont la consommation réelle est incertaine. Fixer seuils et populations avant la campagne. Comparer au parcours manuel sur les mêmes cas, y compris les abstentions et les refus légitimes.

## 11I · Variantes de déploiement

| Placement candidat | Dossier, traitements et connexions | Condition de choix et repli |
|---|---|---|
| Interne supervisé | Dossier et registre dans le périmètre approuvé. Remise manuelle de références. Aucun modèle nécessaire. | Premier parcours de qualification. Si indisponible, examiner L20 et rapprocher les versions au retour. |
| Hybride | Dossier interne, accès limités aux sources existantes. Inférence Bedrock éventuelle sur extrait admis. Exécution AgentCore examinée séparément. | Choisir si le gain est établi et chaque destination admise. Revenir à la lecture interne si elle reste indépendante. |
| AWS géré | Dossier et coordination dans des zones AWS autorisées avec séparation des environnements et flux vers le SI interne à instruire. | Exiger revue 7C et 10C, restauration contrôlée, maîtrise des coûts et procédure de sortie. Sans voie de reprise admissible, suspendre. |

**Décisions encore ouvertes.** L’entreprise doit désigner les référentiels d’identité et de droits, les emplacements de stockage, les durées de conservation, les objectifs de restauration et de perte de données admissible. Vérifier les capacités effectives de chaque outil sur sa version avant sélection. Aucun fournisseur, service ou mécanisme de réplication n’est présumé qualifié.

**Revue de passage.** Faire rejouer au minimum une reprise sans modèle, deux engagements concurrents, un retrait avant restitution et une indisponibilité du chemin AWS. Sur chaque cas, demander la référence du lot, les preuves conservées, l’autorité de reprise et le coût restant. Les vues HTML accompagnent la revue. Ce chapitre décrit des contrats proposés. Aucun composant déployé, essai fournisseur ou verdict indépendant 6E.
