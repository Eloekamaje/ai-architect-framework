# 8F · Produire, réviser et valider les livrables

**Atelier Architecte IA · v0.52 · 30 décembre 2026 · Conception pour revue**

## 1. Une décision à maintenir cohérente

L’architecte prépare un dossier pour choisir le prochain investissement. La synthèse destinée au comité doit rester compréhensible sans ouvrir les annexes. Le lecteur technique doit pouvoir retrouver chaque preuve et chaque limite de l’avis.

**Exercice SIM-8A-01.** R1 désigne le point de départ de 8E. R2 est une variante documentaire fictive. La version du framework, la révision du dossier et la version du portail sont trois identifiants distincts.

| Repère | Fait admis pour l’exercice | Limite |
|---|---|---|
| 8D · P05 et P06 | Le 3 juillet 2026, le cas du 12 mai sous r17 retourne J au lieu de A. | La cause technique reste inconnue. |
| 8D · P03 et P04 | Une correction est décrite en r18. | L’intention de corriger ne démontre aucun résultat. |
| 8F · P11 | Attestation fictive du responsable de livraison, datée du 30 décembre 2026. Le portail de production du réseau de détail est en r18 à cette date. | Aucune preuve du paramétrage, du résultat, des droits ou de la situation en gestion privée. Revalider à la prochaine bascule. |

**Changement de formulation.** R1 demandait quelle révision servait le réseau. R2 demande si la révision identifiée sélectionne la bonne procédure. L’option A conserve le portail. B corrige localement les défauts confirmés. C ajoute une recherche hybride et D une synthèse Bedrock. C et D demeurent différées.

## 2. Préparer une édition avec l’architecte

1. **Identifier le lecteur et l’acte demandé.** Le métier valide la règle, les responsables techniques qualifient les observations, le comité examine la demande. Nommer le signataire habilité pour chaque acte.
2. **Définir la base commune.** Enregistrer le mandat, la révision de départ, les preuves datées, les décisions proposées et les réserves ouvertes. Nommer les objets sans ambiguïté, par exemple « option A » et « procédure A ».
3. **Choisir les livrables.** Utiliser la sélection 7E. Pour chaque gabarit, indiquer modifier, conserver ou exclure avec motif. La matrice 8F consigne le traitement envisagé pour les treize gabarits. Elle ne vaut pas attestation d’une mise à jour de treize documents.
4. **Proposer les écarts.** Présenter à l’architecte l’ancienne formulation, la nouvelle, la preuve et les annexes touchées. Garder l’historique R1 intact. Si un auteur a modifié la même section, rapprocher les deux versions et soumettre le désaccord à l’auteur responsable.
5. **Adapter la diffusion.** Examiner pour chaque public la classe, les destinataires, le canal, la validité et les dérivés. Retirer les détails à diffusion restreinte de la synthèse. Si une réserve ne peut être détaillée, conserver son effet sur la décision et renvoyer à un responsable habilité.
6. **Contrôler et soumettre.** Réconcilier titres, légendes, dates, chiffres, périmètres et états des décisions. Vérifier les exports, les annexes, les renvois et les pièces jointes. Identifier la révision exacte examinée. L’architecte choisit ensuite les documents à soumettre.

### Règles par état

| État | Condition d’entrée | Ce qui empêche la progression |
|---|---|---|
| Brouillon | Objet, auteur et périmètre définis | Décision demandée ambiguë |
| Pour revue | Sources et hypothèses distinguées, réserves attribuées | Contradiction masquée ou pièce inaccessible au relecteur sans substitut admissible |
| Prêt à soumettre | Cohérence examinée, commentaires bloquants traités et traçabilité L04 établie | Changement de version ou d’audience après contrôle |
| Décidé | Autorité, date, objet, portée, conditions et référence de l’acte enregistrés | Accord oral ambigu ou décision sur une autre révision |
| Diffusé | Version exacte, destinataires et canal autorisés, diffusion constatée | Droit expiré ou export différent du document approuvé |
| Remplacé | Successeur identifié et anciens destinataires à informer selon le processus interne | Un historique doit rester identifiable selon la politique de conservation |

Un avis de report peut être prêt à soumettre alors que le pilote reste bloqué. Pour une correction de forme, conserver la trace du changement et vérifier l’export. Pour une modification du fond, rouvrir les validations concernées. Aucun acte de R1 ne se transfère automatiquement à R2.

## 3. Extraits de travail R2

### ADR-01 · Orientation proposée, sans signature

**Choix soumis.** Qualifier A sur r18 pour le détail avant toute décision de financer B. Si le résultat est conforme sur les cas convenus, éviter la correction redondante sur ces cas. Si une erreur persiste, analyser séparément le filtre, les paramètres et la fraîcheur des données avant de chiffrer B. En l’absence de constat exploitable, conserver la réserve.

**Conséquence.** Une étape de validation supplémentaire est requise. Aucun montant d’économie n’est démontré. L22 reste à instruire pour le choix d’architecture, L24 pour une éventuelle acceptation de risque et L28 pour le pilote. Aucune autorisation d’exécuter des essais en production.

### RFC-01 · Projet de consultation technique

**Destinataires envisagés** — Propriétaire métier, responsable du portail, validation et accès. **Retour attendu avant J2** — Confirmer la règle applicable aux dates frontières et les conditions de comparabilité avec la version attestée. Indiquer pour chaque objection la preuve, le segment et le changement demandé. Aucune consultation envoyée.

| Cas G07 · réseau de détail | Attendu pour la revue sur données fictives | Résultat r18 |
|---|---|---|
| Dossier du 12 mai, consultation du 3 juillet | Procédure A si les droits sont valides | Inconnu |
| Dossier du 30 juin, consultation du 3 juillet | A au dernier jour de validité | Inconnu |
| Dossier du 1er juillet, consultation du 3 juillet | J au premier jour de validité | Inconnu |
| Deux textes applicables pour le même réseau | Abstention si aucune préséance confirmée | Inconnu |
| Droit retiré entre recherche et ouverture | Aucun contenu restitué à l’ouverture | Inconnu |

Les dates sont en 2026. Pour une reproduction ultérieure, utiliser un historique maîtrisé avec date de consultation simulée. Documenter révision, paramètres, corpus, environnement, population et écarts avec le contexte initial. Un résultat en environnement de validation ne démontre pas à lui seul le comportement de production.

### G06, G08 et G10 · Risques, coût et trajectoire

| Jalon | Responsable et pièce attendue | Suite autorisable après examen |
|---|---|---|
| J1 · Préparer | Livraison et métier confirment P11, la règle et la comparabilité du corpus. | Soumettre le protocole et les accès requis à l’autorité compétente. |
| J2 · Qualifier | Validation fournit les résultats par cas et explique les écarts. Accès et exploitation instruisent P08 à P10. | Conserver A sur le périmètre démontré, étudier B ou reporter. Aucun passage automatique au pilote. |
| J3 · Arbitrer | Architecture et FinOps rapprochent les risques, les coûts et les preuves par segment. | Enregistrer la décision et ses conditions dans G04 puis fixer le prochain contrôle G13. |

**Estimation.** Comparer sur la même période le coût de qualification et de maintien de A au coût de qualification, correction, migration et exploitation de B. Compter la qualification commune une fois dans chaque scénario. Documenter les heures par rôle, les tarifs approuvés, la devise, le volume et les incertitudes. Les 240 minutes-personnes de 8C représentent une hypothèse de revue. Elles ne chiffrent ni le développement ni l’exploitation. En l’absence de tarifs, le budget demeure inconnu.

**Réserves.** P08 laisse le retrait de droit ouvert. P09 et P10 empêchent de qualifier les traces du repli. Maintenir la réserve sur le pilote et suspendre tout transfert non couvert. Si le référentiel est indisponible, conserver l’arrêt sans extrait prévu en 8E.

## 4. Traiter les commentaires et les changements tardifs

| Commentaire simulé | Traitement proposé | Responsable et clôture |
|---|---|---|
| CR1 · « Écrivons que le défaut est résolu. » | Refuser cette formulation. P11 couvre la livraison. Ajouter « efficacité à établir » dans le titre de la note. | Validation, après examen des résultats J2. |
| CR2 · « Étendons la conclusion à la gestion privée. » | Maintenir cette population hors portée. Demander une règle et une preuve de version propres à ce réseau. | Métier, après nouveau cadrage. |
| CR3 · « Retirons la réserve sur les traces pour alléger la note. » | Conserver la conséquence opérationnelle dans la note et les détails dans l’annexe autorisée. | Sécurité, après examen de la destination et de la rétention. |

Conserver le commentaire, sa cible, la révision, l’auteur, la réponse motivée et l’état de clôture. Une correction proposée ne clôt pas le commentaire. Un désaccord matériel persistant est présenté au décideur avec ses conséquences.

**Exercice de rupture.** Après préparation de la note, un retour arrière partiel vers r17 est signalé. Suspendre la diffusion de R2 et identifier les populations touchées. Ouvrir R3, dater P11, séparer les résultats par version et réviser la vue 01, le comparatif, l’ADR et le support exécutif. Si R2 a déjà circulé, préparer un avis de remplacement pour ses destinataires habilités. Conserver les résultats encore valides. Ne déclarer aucune notification effectuée sans preuve.

## 5. Contrôle de sortie et relève

Le relecteur compare le dossier consultable hors ligne **Dossier_Comite_8F.html** avec **Matrice_Impacts_8F.csv**. Il vérifie que la synthèse et la vue de contexte limitent P11 au détail, que les cas restent sans résultat, que B demeure conditionnelle et que la publication ne vaut pas autorisation de pilote. Une anomalie sur ces points bloque la diffusion.

**Relève 8G** — SIM-8A-01, R2 pour revue. Dernier fait P11. Prochaine action J1. Commentaires CR1 à CR3 à suivre. Aucun envoi, accord, résultat r18 ou essai réel. La validation indépendante 6E reste ouverte.
