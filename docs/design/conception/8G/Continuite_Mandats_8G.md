# 8G · Piloter plusieurs mandats et assurer la relève

**Atelier Architecte IA · v0.53 · 30 décembre 2026 · Conception pour revue**

**Situation de travail.** À 9 h, l’architecte dispose de 90 minutes. Un contrat d’événements doit être arbitré à 9 h 30, un dossier de comité repris à 10 h et une revue de modèle préparée avant 11 h. Quelle décision risque de devenir irréversible si l’on attend ?

Les horaires, mandats complémentaires et rôles de cette séance sont fictifs. Les trois dossiers ne sont visibles ensemble que pour le lecteur supposé habilité à cette vue. Aucun échange, changement de droits ou transfert réel.

## 1. Ce que voit l’architecte en début de séance

| Mandat | Décision attendue | Travail utile maintenant | Limite |
|---|---|---|---|
| SIM-8G-02 · Contrat Kafka local | Faut-il retirer la date d’effet du prochain contrat ? | Vérifier la compatibilité et demander un maintien transitoire si les consommateurs restent inconnus. | Le propriétaire du contrat arbitre le changement. |
| SIM-8A-01 · Portail, 8F R2 | Comment qualifier la version livrée ? | Préparer J1 et faire reformuler la portée par le repreneur. | La livraison r18 ne démontre pas l’efficacité du filtre. |
| SIM-8G-03 · Synthèse interne avec Bedrock | La destination de secours est-elle admissible ? | Réclamer une attestation de destination et vérifier les alternatives déjà autorisées. | Le flux concerné reste suspendu. Aucun modèle n’est appelé. |

> **Atelier** — Le gel du contrat arrive en premier. Je propose de préparer la question de compatibilité avant 9 h 20. La relève du portail garde ensuite trente minutes. La revue Bedrock peut avancer sur la liste des pièces manquantes sans envoyer de contenu.

**Règle de priorité proposée.** Un incident actif suspecté déclenche le parcours PB-11. Pour le travail ordinaire, écarter les gestes interdits, examiner les échéances irréversibles, puis les travaux qui débloquent d’autres décisions. En cas d’égalité, privilégier la date utile la plus proche. Si les engagements sont incompatibles, présenter les conséquences de chaque report au responsable habilité via X01 et PB-13. Inscrire le motif de tout report et son prochain point de revue.

Le tableau Priorites_Mandats_8G.csv réserve 20 + 30 + 15 minutes de travail et 25 minutes d’aléa. Il s’agit du temps d’un architecte. Les charges collectives de 8C gardent leur propre comptabilité. Un créneau ne transfère aucun budget entre mandats.

**Variante à 9 h 15.** Une urgence indépendante mobilise l’architecte pendant 20 minutes. Au retour à 9 h 35, le gel de 9 h 30 est déjà passé. La réserve globale suffit en volume mais l’échéance est perdue. Avant l’interruption, si la situation le permet, préparer une demande de report ou de relais habilité. Au retour, vérifier la décision effectivement prise. Si un relais a couvert les cinq minutes restantes du contrat, la relève de trente minutes finirait encore à 10 h 05. Faire arbitrer sa réduction ou son report, puis réviser la file. Ne jamais déclarer la relève acquise du seul fait de l’heure.

## 2. Préserver les frontières de chaque mandat

| Vue | Contenu admissible | Contrôle à refaire |
|---|---|---|
| Agenda personnel | Alias visible, échéance, responsable, prochain geste et blocage autorisés | Filtrer avant affichage, y compris totaux et plages susceptibles de révéler un dossier caché. |
| Dossier actif | Sources, réponses, hypothèses, droits, budget et décisions de cette seule révision | Vérifier mandat, identité, finalité, version et droit sur chaque objet. |
| Arbitrage transversal | Point commun autorisé, contrainte et conséquence expurgées | Vérifier l’autorisation de rapprochement et le public des deux côtés. |
| Mémoire réutilisable | Leçon distincte, limites, provenance autorisée et date de réexamen | Revoir L19 pour le retour expurgé, L06 pour le partage et L27 si la méthode évolue. |

**Clé documentaire.** Utiliser le mandat, la révision et l’identifiant local ensemble. SIM-8A-01 / R2 / ADR-01 ne désigne aucune décision de SIM-8G-02. Une référence peut elle-même révéler un projet sensible. En cas de droit inconnu, travailler seulement sur une formulation générique admissible.

### Passer du portail au dossier Bedrock

1. Arrêter le travail du portail sur R2. Noter P11, J1, les réserves et les réponses attendues. Identifier les travaux encore en cours et les suspendre si leur mandat ne permet pas la poursuite.
2. Fermer le contexte du portail. Écarter ses pièces jointes, extraits, instructions, historique de conversation et résultats temporaires du nouveau contexte. Respecter pour l’original les obligations de conservation 5H.
3. Ouvrir SIM-8G-03 avec ses propres habilitations et sa fiche de version. Si l’environnement ne garantit pas la séparation, suspendre la consultation et examiner la continuité manuelle L20.
4. Si une réponse sur le portail arrive pendant la revue Bedrock, la réserver au dossier d’origine. Au retour, comparer version, droits et portée avant de l’utiliser. Une réponse sans rattachement fiable reste à clarifier.

Ces contrôles s’appliquent quel que soit l’environnement de travail envisagé, notamment Claude Code, Copilot CLI ou une orchestration sur AgentCore. Leur mise en œuvre technique reste à concevoir et à tester.

## 3. Examiner un conflit entre dossiers sans les fusionner

**Signal fictif.** SIM-8G-02 propose de remplacer la date d’effet par une date de réception dans un contrat Kafka. Le portail exige une sélection à la date du dossier. La preuve 8D · P07 décrit une notification. Elle ne prouve ni la consommation de ce contrat par le portail, ni son rôle dans le filtrage.

| Vérification autorisée | Conclusion | Suite |
|---|---|---|
| Même nom de champ, consommateurs non confirmés | Dépendance possible | Demander au propriétaire une attestation de consommation et de version. |
| Portail abonné uniquement pour invalider le cache | Pas de conflit de sélection démontré | Vérifier la convergence après retard et le comportement en cas de notification absente. |
| Le portail utilise le champ retiré pour calculer la validité | Incompatibilité de contrat si les versions et dates se recouvrent | Proposer coexistence temporaire ou migration coordonnée, avec critères de retrait et repli. |
| Aucun droit de rapprocher les dossiers | Aucune conclusion croisée admissible | Demander au responsable habilité un avis de compatibilité sans dévoiler un autre mandat. |

**Formulation partageable sous réserve d’autorisation.** « Des consommateurs actifs utilisent-ils la date d’effet pour une décision métier sur la version qui sera retirée ? Merci de confirmer la couverture de l’analyse et les exceptions. »

Si le conflit est confirmé, ouvrir deux suivis locaux. Le responsable intégration instruit la compatibilité du contrat. Le responsable portail vérifie le filtre et le repli. L’arbitre transversal examine seulement la contrainte commune et la séquence des changements. Chaque dossier conserve son autorité, ses objections et ses décisions L22. Une résolution exige une preuve pour chaque consommateur concerné ou une exception explicitement traitée.

**Leçon candidate.** « Séparer la date d’effet de la date de réception lors d’une revue événementielle. » Retirer identifiants, noms de flux et détails de l’incident. La leçon propose une question pour un prochain mandat. Le prochain propriétaire établit la règle applicable. Si le droit de partage est retiré, suspendre le réemploi et réexaminer les conclusions qui en dépendent.

## 4. Reprendre un dossier après interruption

> **Architecte** — Je reprends le portail. Peut-on conclure que le défaut est corrigé ?
>
> **Atelier** — R2 atteste la livraison de r18 sur le réseau de détail au 30 décembre. Le résultat du cas du 12 mai sous r18 manque toujours. J1 consiste à confirmer la version actuelle, la règle et la comparabilité du cas avant de soumettre le protocole.

**Après plusieurs semaines**, refaire d’abord le contrôle des droits et des changements intervenus depuis le dernier arrêt. Vérifier les dates d’effet, le déploiement courant, les exceptions échues, les retours tardifs et les décisions signées depuis. Présenter les changements avant de poursuivre. Si le portail a subi un retour arrière partiel, isoler les populations, suspendre la diffusion de R2 et préparer R3 selon 8F. Ne pas effacer le constat historique r17.

**Mode manuel.** Si L20 est admis, reprendre la dernière fiche datée dans un emplacement autorisé. Numéroter les ajouts, désigner un rédacteur et noter les décisions non vérifiables. À la restauration, comparer les deux versions à leur base commune. Faire trancher les écarts matériels avant d’identifier la nouvelle édition courante.

## 5. Transférer la responsabilité

Fiche_Releve_8G.csv contient une colonne d’exemple et une colonne vierge. Pour un mandat réel, créer une copie sans les valeurs de démonstration. N’y conserver que les références que le repreneur peut connaître.

- **Titulaire** — Préparer une révision datée, signaler les gestes suspendus et les engagements en cours. Ne transmettre aucun secret, jeton ou droit personnel.
- **Repreneur** — Vérifier ses propres accès. Reformuler la décision, le dernier fait établi, l’incertitude déterminante et le geste suivant. Signaler les pièces manquantes.
- **Responsable du mandat** — Examiner cette reformulation, accepter ou limiter la reprise L05 et préciser l’heure effective. Tant que l’acte manque, maintenir l’attribution actuelle et signaler toute indisponibilité.
- **Après acceptation** — Rapprocher les tâches en attente, éviter une double prise en charge et faire réexaminer les habilitations du titulaire sortant. Une reprise partielle désigne explicitement le responsable du reste.

**Critère d’échec.** Si le repreneur conclut que r18 est validée ou que le pilote est autorisé, la relève doit être reprise. Si une pièce essentielle ne lui est pas accessible, demander une attestation admissible ou limiter le périmètre transféré.

## 6. Clore la conception du parcours et préparer la revue indépendante

Scenarios_Revue_8G.csv propose douze situations à jouer sur table. Masquer les réponses attendues, observer le prochain geste et enregistrer l’écart. Relever séparément les divulgations, les reprises non autorisées, les décisions attribuées au mauvais dossier et les échéances manquées sans arbitrage. Mesurer le temps de reprise seulement sur les reprises correctes.

**Revue de bout en bout proposée.** Ouvrir le mandat selon 8A, reprendre les questions de 8B, préparer les lots 8C, qualifier les pièces 8D, défendre le choix 8E, réviser le dossier 8F, puis changer de mandat et assurer la relève selon 8G. Faire reconstruire la décision par un lecteur indépendant sur les seules pièces admissibles. Conserver ses objections, les corrections et les critères à rejouer.

Les sept volets sont documentés. Les scénarios restent à jouer, la validation indépendante 6E demeure ouverte et aucune décision de lancer l’implémentation n’est prise.
