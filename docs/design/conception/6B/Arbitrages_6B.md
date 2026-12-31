# Atelier Architecte IA · Arbitrages de conception 6B

**Édition 0.37 | 29 décembre 2026 | Revue documentaire**

## Décision de conception

L’architecte part du mandat et de l’existant. Il peut conclure par le maintien de la solution en place, une demande de preuve ou une étude ciblée. L’usage d’un assistant agentique pour préparer l’avis ne présume ni l’autonomie de la solution étudiée ni le recours au cloud.

La question la plus utile pour reprendre un dossier est « Quelle décision puis-je défendre avec les pièces dont je dispose aujourd’hui ? ». Dans D02, une seule question sur le seuil peut suffire à poursuivre. Dans D08, le partage des traces entre deux options justifie une analyse plus large.

## Corrections apportées au corpus

| Audit | Règle de lecture appliquée | Pièces principales |
|---|---|---|
| A01 | Entrées alignées sur la conception. Les instructions historiques de rejeu de la racine restent consultables dans la version archivée. | 00_LIRE_EN_PREMIER, README, AGENTS |
| A02 | La priorité historique à OpenCode est retirée. Distinguer poste de travail, hébergement et inférence. | Harnais, sommaire, clarification 5J |
| A03 | Les mesures portent leur campagne et leur variante. Dans D01, B produit une synthèse. Dans D08, B retrouve les références sans génération. | PB-06 à 09, rapports D01, fiches D08 |
| A04 | Qualifier chaque code par sa fonction et son dossier. Un code isolé appelle une clarification. | Retour D01, cas PB-05, exemple AWS, matrice 5L et flux 5J |
| A05 | Les deux analyses D01 sont rapprochées dans la revue croisée. La décision de reprise reste spécifique à chaque flux. | securite/Rapport et classification/Rapport, Revue |
| A06 | Une option locale conserve les contrôles internes. Le socle AWS intervient lorsqu’une option AWS est étudiée. | Plan D02, formulaire, orchestration et avis illustratifs |
| A07 | Chaque guide ciblé commence par les entrées, la démarche, le livrable et les conditions d’arrêt. Le cas de laboratoire est identifié à part. | PB-02 à PB-09 |
| A08 | T17 traite le partage et le passage d’un résultat expurgé selon le besoin. L27 ouvre une branche distincte si la méthode doit évoluer. | PB-14 et matrice métier 5M en Markdown et CSV |
| A09 | La question de financement de l’étude D08 est distincte des actes de risque et du pilote. | Modele et registre D08 |
| A10 | Le socle et les deux Lens ont chacun une condition et un état de couverture. | Referentiel_AWS |
| A11 | Un registre relie dommage, traitement, détection, réaction, test et risque résiduel. | Risques_Solutions, exemple R02 et DC01 |

**Limites de portée.** A10 et A11 restent ouverts sur le fond. L’inventaire complet du socle AWS et l’évaluation de toutes les familles de risques demandent un travail dédié. Le guide d’entretien et la gouvernance ne remplacent aucune délégation réelle. Les décisions sont proposées pour le framework et ne constituent aucune règle approuvée par une entreprise.

## Relecture des six scénarios

Comparaison sur pièces des règles et exemples existants avec les conclusions attendues dans l’audit. Les résultats décrivent la cohérence documentaire. La reprise indépendante par une autre personne reste prévue en 6E.

| Cas | Conclusion de la revue | Élément qui changerait la décision |
|---|---|---|
| D02 · Formulaires | Le plan et le parcours d’entretien demandent le seuil. Examiner le moteur local et conserver les deux types d’erreurs. | Seuil et population confirmés par l’équipe Processus. Une option AWS explicite ouvrirait la revue complémentaire. |
| D01 · Kafka arrêté | Contexte_Entreprise et PB-08 distinguent authentification, droit courant et purge. Un retard seul ne démontre aucune fuite. | Vérifier le refus après retrait et le maintien du témoin autorisé, puis mesurer la purge. Le propriétaire qualifie les flux affectés. |
| D03 vers D08 · TR-01 | Selon 5H et le dossier directeur, la question du retrait est réutilisable sous conditions. Le visa D03 reste attaché à D03. | Version expurgée autorisée pour D08 et admission par la cible, ou création d’un test indépendant. |
| D08 · Repli de C inconnu | Préparer la demande de comparaison fictive A/B. Maintenir la réserve sur l’envoi réel de C et instruire les traces communes à B et C. | Le propriétaire des données qualifie le repli. L’équipe responsable des traces confirme champs, lieux et durées. Le pilote garde son propre dossier. |
| D07 · Migration Bedrock | ModelOps 5G maintient la candidate suspendue dans la simulation malgré son coût inférieur. | Nouvelle évaluation de la révocation, des régions et de la capacité de pointe sur une version identifiée. |
| T17 · Leçon locale | PB-14 et les deux formats de la matrice distinguent le réemploi, le partage et la révision générale. | Une proposition de modification du framework déclenche l’étude L27 et les contrôles K03, K04, K05, K18 et K20. |

## Conservation et contrôle

La version 0.36 complète se trouve dans le répertoire historique du ZIP. Elle contient la base du contrôle 6A avec sa numérotation de lignes. La version active préserve les chemins précédents et les 47 paires de copies synchronisées. Le journal des modifications indique les empreintes avant et après révision. Les programmes et les PDF gardent leur état antérieur. Aucune exécution technique du framework n’est requise.

**Prochaine décision 6C.** Pour chaque domaine, attribuer le document de référence et préciser qui peut le modifier. Si deux consignes actives sont incompatibles sur le même périmètre, conserver les deux pièces, suspendre la conclusion touchée et soumettre le conflit à leur responsable.
