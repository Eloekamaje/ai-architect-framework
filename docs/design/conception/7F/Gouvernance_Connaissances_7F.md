# 7F · Maintenir les connaissances de l’Atelier Architecte IA

**Édition 0.46 · 30 décembre 2026 · Proposition de conception**

## Décision directrice

Conserver une version de référence pour chaque décision et une voie distincte pour les changements en cours d’examen. Un avis fournisseur peut conduire à suspendre une utilisation, sans pour autant autoriser le modèle suivant. Un repli doit lui aussi être qualifié à la date où l’on veut l’utiliser.

**Exemple.** Une région supplémentaire devient possible pour une route de secours. La première question est de savoir quels dossiers emploient réellement ce profil et quelles classes de données y transitent. Si le chemin ne peut être délimité, maintenir la réserve sur les traitements concernés. Continuer les travaux indépendants autorisés. Une nouvelle revue de toutes les solutions serait inutile si l’inventaire prouve que la route est absente ailleurs.

## 1. Utiliser les trois registres

| Pièce | Usage | Limite |
|---|---|---|
| Sources_Veille_7F.csv | Retrouver le document officiel, le signal utile et le responsable proposé. | Les 13 sources AWS ont été consultées sur le Web. Les quatre autres entrées décrivent des pièces à obtenir selon le mandat. |
| Dependances_AWS_7F.csv | À partir d’une pratique ou d’un groupe 7C, repérer les risques, options, critères, guides, actes et livrables candidats. | Les correspondances ne prouvent aucune utilisation réelle. L’inventaire et les versions du mandat départagent les candidats. |
| Registre_Changements_7F.csv | Documenter un signal, son traitement et la décision de publication ou de retrait. | Distinguer les constats documentaires, les simulations et la ligne vierge. Les exemples ne sont pas des avis fournisseur. |

**Parcours de lecture.** T16 et PB-12 ouvrent l’analyse. Utiliser G13 pour un changement identifié, G11 si plusieurs équipes doivent donner un avis et G04 pour chaque décision autonome. PB-13 organise l’arbitrage. Conserver la trace d’un changement examiné sans impact avec la preuve de son exclusion. PB-14 et T17 encadrent le partage ultérieur d’une leçon.

## 2. Ce que couvre la veille existante

Au 30 décembre 2026, la veille AWS pour l’Atelier IA est active chaque lundi à 9 h, heure de Toronto. Sa première exécution planifiée est le 4 janvier 2027. Aucun résultat d’exécution n’était enregistré lors de la vérification. La tâche suit les deux Lens IA, leurs sources JSON et les annonces Bedrock et AgentCore pertinentes. Elle signale les changements matériels et les impossibilités persistantes de vérification. Elle ne publie aucune modification.

Le périmètre 7F proposé est plus large. Il inclut explicitement les notes du socle Well-Architected, les fiches individuelles des modèles retenus, les routes effectives et les règles internes. Le calendrier et la consigne existants sont inchangés. L’examen des 13 pages publiques ne constitue ni un nouveau téléchargement des fichiers JSON ni une inspection de compte. Une absence de notification ne prouve donc pas que chaque source est inchangée.

| Déclencheur proposé | Traitement | Condition de sortie |
|---|---|---|
| Revue périodique | Comparer les éditions et les changements de contenu, y compris sous identifiant inchangé. | Source vérifiée, changement qualifié ou impossibilité documentée. |
| Avant décision, migration ou reprise | Vérifier le statut du modèle, les destinations, les quotas, les autorisations et les preuves de la version précise. | Preuves à jour pour le périmètre qui va être décidé. |
| Avis de retrait ou changement de droit | Identifier les opérations exposées sans attendre le prochain cycle. | Mesure conservatoire proposée à l’autorité et reprise conditionnée. |
| Exposition présumée ou interruption en cours | Priorité à PB-11 et L25. Conserver uniquement les éléments permis. | L26 reste distinct de la décision de publication du framework. |

## 3. Comparer les sources et traiter les conflits

1. **Identifier.** Consigner émetteur, URL ou référence interne, édition, date de consultation, date d’effet, produit, région et portée. Conserver une copie ou une attestation seulement si les droits le permettent.
2. **Comparer.** Distinguer présentation modifiée, ajout, suppression, déplacement, scission, fusion et changement de sens. Comparer le contenu utile et les conditions d’application. Une empreinte différente invite à examiner le changement. Une empreinte identique ne garantit pas la validité des permissions.
3. **Qualifier.** Une page inaccessible, un format inconnu ou un historique incomplet donne un état « à vérifier ». Conserver la dernière observation avec sa date. Demander une preuve alternative à la personne compétente. Aucune relance automatique d’une opération métier.
4. **Rapprocher.** Comparer l’offre du fournisseur, la configuration effective, les textes internes et les autorisations du mandat. La disponibilité annoncée et l’autorisation interne répondent à des questions différentes. En présence de consignes incompatibles, appliquer 6C et suspendre la conclusion dépendante.
5. **Délimiter.** Lister les composants réellement touchés, leurs consommateurs, les décisions à rouvrir et celles dont le maintien reste justifié. Ne transmettre aucun dossier interne à une veille publique.
6. **Décider.** Conserver sans changement, demander une pièce, préparer une alternative, proposer un retrait ou soumettre une révision. Enregistrer la personne qui tranche, la portée, la date et les motifs. Une proposition en attente ne peut pas remplacer la référence.

### Ordre d’attention proposé

- **Usage à protéger immédiatement.** Droit révoqué, destination interdite, effet inconnu ou suspicion d’exposition. Déclencher le circuit interne compétent et tracer ce qui doit rester suspendu.
- **Échéance imposée.** Calculer la date de début au plus tard à partir de la première limite applicable, après déduction des délais de qualification, d’arbitrage, de transition et de marge. Si cette date est dépassée, saisir le responsable du mandat immédiatement.
- **Amélioration facultative.** Décrire le bénéfice et la preuve qui justifieraient de rouvrir une décision. Conserver l’existant quand la nouvelle option n’apporte pas de gain défendable.

## 4. Bedrock et AgentCore

### Fiche de version à compléter avant de recommander une migration

| Rubrique | Élément à produire |
|---|---|
| Identité | Fournisseur du modèle, canal d’accès, identifiant exact, révision, type de ressource et date de lancement sur Bedrock. |
| Cycle de vie | Politique applicable, statut observé, date minimale annoncée, date effective de fin si publiée, source, date de vérification et exceptions propres à la fiche. |
| Portée | Compte et environnement autorisés, région source, profil, destinations possibles, repli, traces, garde-fous et finalités. |
| Dépendances | Consignes, outils, mémoire, représentations vectorielles, index, cache, quotas, mode de facturation et versions compatibles. |
| Comparaison | Référence, candidate et solution minimale. Résultats appariés, segments critiques, coût complet, capacité et solution de sortie. |
| Responsabilités | Responsable de version, propriétaire des données, responsable de conservation, autorité de service et signataires des décisions concernées. |

**Choix de la politique.** AWS distingue les modèles lancés sur Bedrock avant le 7 septembre 2026 (S06) de ceux lancés à partir de cette date (S05). Utiliser la date de lancement sur ce service, et non la date d’adoption interne. Si elle manque, rechercher la fiche exacte. Une borne « pas avant » indique une date minimale de disponibilité, sans fixer automatiquement un retrait. Ne pas appliquer un préavis uniforme à tous les modèles.

**État et échéance.** La politique présente trois étapes de cycle de vie. Le champ de statut documenté en S07 expose ACTIVE et LEGACY. Pour établir une échéance, vérifier aussi la fiche et les avis applicables. Un résultat d’inventaire absent ne permet pas, à lui seul, de conclure à la fin de service. Ne pas importer automatiquement la date d’un fournisseur en accès direct dans un dossier Bedrock.

**Routage.** Selon S09 et S10, les destinations possibles d’un profil global peuvent évoluer. Une liste géographique reste rattachée à son profil précis. Un nouveau profil se qualifie séparément. Comparer les destinations possibles et les restrictions effectives, y compris la configuration de secours. Une trace de traitement dans une seule région ne prouve pas que les autres sont exclues.

**AgentCore.** Examiner uniquement les capacités réellement utilisées. Un changement de contrat d’outil appelle un test de refus hors mandat. Un changement de mémoire appelle un test entre dossiers et après révocation. Un changement de reprise appelle le scénario OP-17 de 6E. Si une opération est d’effet inconnu, conserver son identifiant et demander la réconciliation au destinataire.

## 5. Propager un changement sans tout rouvrir

La matrice reprend les 126 groupes et les 458 codes du relevé 7C. Elle distingue une référence explicite dans un critère 7D d’une correspondance indirecte par risque commun. Une cellule vide dans les critères directs signifie qu’aucun critère 7D ne cite ce groupe comme référence principale. Les options 7A sont obtenues par les risques 7B. Les activités et gabarits principaux sont rapprochés par les playbooks de 7E. Ces liens élargissent la recherche. Une correspondance seule ne suffit jamais à déclarer un impact.

**Exemple de lecture · GENREL05.** Une nouvelle région potentielle déclenche la revue des risques R06 et OP02. Filtrer les candidats sur le profil exact. Examiner M7D-03 pour la destination, M7D-21 pour la reprise et M7D-23 pour la réversibilité. Si une recherche locale ne dépend ni du modèle ni de ses traces, justifier son exclusion. Si les journaux sont partagés, conserver la réserve sur les deux variantes. Documenter l’avis dans G13 et mettre à jour G02 ou G10 si la conception ou la reprise change.

**Exemple de lecture · AGENTSEC02.** Un contrat d’outil modifié renvoie directement à M7D-16. Vérifier si l’appel existe dans le mandat avant de rouvrir G12. L21 concerne l’investigation. L’autorisation d’une écriture doit venir du processus métier.

**Hors index.** Pour une nouvelle pratique ou un nouveau produit, ouvrir une ligne provisoire sans inventer de code AWS. Examiner les flux 5J, les risques et les autorités. S’il manque un critère discriminant, proposer une extension 7D avant la qualification. Pour une pratique supprimée, conserver la référence historique et chercher la couverture de remplacement. Sans équivalent, rendre l’écart visible dans le dossier.

## 6. Approbation et retour arrière

| Objet | Autorité proposée selon 5L | Preuve minimale |
|---|---|---|
| Information transmise à un expert | L02 · propriétaire de la pièce | Périmètre et destinataire admis |
| Réutilisation d’une leçon ou d’un résultat | L06 et L19 selon le cas | Version expurgée et admission de la cible |
| Destination et conservation | L10 et L15 | Classe, finalité, région, champs et durées |
| Qualification de version | L18 | Cas comparables, régressions et capacité de retour |
| Décision d’architecture | L22 | ADR, objection, dépendances et alternative |
| Publication du framework | L27 | Analyse d’impact, contre-revue, visas et procédure de retrait |
| Ouverture d’un pilote | L28 | Périmètre, préalables et signataire habilité |

**Version candidate.** Conserver les éditions précédentes et produire un journal des changements. Vérifier liens, copies, identifiants, règles supprimées et correspondances. Refaire les cas 6E affectés avec un lecteur indépendant. Distinguer correction de forme, extension compatible et rupture qui impose une nouvelle revue. La numérotation documentaire 0.46 identifie ce dossier de conception. Elle n’atteste aucune approbation d’entreprise.

**Retrait d’une publication.** Suspendre l’emploi des fiches défectueuses. Repérer les mandats et documents dérivés qui les citent. Conserver les deux versions et la justification du retrait. Restaurer uniquement les références encore valides. Une ancienne autorisation révoquée demeure révoquée. Faire approuver la correction et notifier les responsables par les circuits internes prévus.

**Retour d’un service.** Vérifier disponibilité, habilitations, destinations, compatibilité de l’état et preuves de la version de repli. Si le modèle précédent n’est plus utilisable, proposer une recherche seule, un parcours déterministe ou une reprise humaine déjà admise. Si aucun repli n’est admissible, maintenir l’arrêt ciblé et saisir l’autorité. Restaurer une archive documentaire ne restaure aucun droit ni aucun service.

## 7. Extension à un autre fournisseur

Créer une fiche distincte par canal de fourniture. Conserver les besoins 5M, les opérations, classes, risques et critères d’essai. Remplacer la politique de cycle de vie, les identifiants, quotas, destinations, conditions de conservation et interfaces par les sources du fournisseur retenu. Pour une solution locale, identifier aussi le propriétaire des correctifs, de la capacité et du support. Marquer chaque correspondance comme démontrée, partielle, inconnue ou absente. Refaire les essais sur les mêmes cas. L’admission d’un modèle sur Bedrock ne couvre pas son utilisation directe.

## 8. Critères d’acceptation pour une revue ultérieure

1. Une pratique conserve son identifiant mais change de sens. Le lecteur conserve l’édition antérieure et rouvre les preuves touchées.
2. Une source publique est inaccessible. Le registre garde sa date antérieure et affiche l’incertitude.
3. Le modèle de repli est retiré. Le plan de retour exclut ce modèle et exige une solution de remplacement qualifiée.
4. Le schéma Kafka change sans évolution des Lens. Le lecteur retrouve la projection et les contrôles de retrait concernés.
5. Une nouvelle version du poste ajoute une source de contexte. Le lecteur vérifie les permissions du canal avant reprise.
6. Une mise à jour est sans effet sur un dossier local. Le lecteur fournit la preuve d’absence de dépendance et évite une campagne inutile.

Ces scénarios restent à éprouver. Les références officielles consultées sont consignées avec leur URL dans Sources_Veille_7F.csv.
