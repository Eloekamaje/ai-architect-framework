# 20 · Peut-on confier une première réalisation à Devin ?

30 décembre 2026 · Atelier 0.65 · Revue sur pièces fictives

**Avis de conception.** Oui pour un premier incrément local, après arbitrage des décisions 16G qui s’y appliquent. Le mandat et ses révisions constituent le point de départ. Une équipe doit pouvoir expliquer pourquoi son avis a changé après une interruption. L’intégration d’un modèle, d’un agent ou d’un connecteur aura sa propre qualification.

Cette revue compare des pièces et recalcule les résultats. L’auteur a eu accès au corrigé 17. Elle ne vaut donc ni contre-revue indépendante ni essai logiciel. Les verdicts de 16F restent vierges. Les propositions ci-dessous ne ferment aucun acte 5L.

## 20A · Gestion de patrimoine — une exception change l’avis

**Mandat G01.** Aider le conseiller à retrouver une procédure applicable. La saisie demeure humaine. PB-01 cadre la décision, PB-04 examine la recherche, PB-06 compare les résultats et PB-07 prépare le comité. Les pièces de l’[exercice 17](../17/Exercice_Reprise_17.zip) sont synthétiques et locales. Vérifier à la reprise le titulaire, le dossier, la finalité et la destination.

**Reprise G10.** Le bordereau cite G09, absent des entrées originales. Sans lui, on peut recalculer G08 mais on ignore le texte de l’avis précédent. Inscrire cette lacune, sans conclure que le comité a accepté B. Pour la variante complète, fournir en plus le [projet G09 reconstitué](G09_SIM_12_01_R1.txt). Ne jamais le présenter comme une pièce originale. Le titre G10 désigne ici la fiche de relève de l’exercice, distincte du gabarit de trajectoire en 7E.

| G08 | Courants ≥ 190/200 | Exceptions ≥ 36/40 | Erreurs critiques permises · 0 | Coût marginal admissible ≤ 15 CAD | Conclusion |
|---|---|---|---|---|---|
| A · recherche filtrée | 190 | 24 | 0 | Référence | Maintenir provisoirement le parcours existant, insuffisant sur les exceptions |
| B · hybride en R1 | 191 | 36 | 0 | 160 / 13 = 12,31 | Étude ciblée envisageable |
| C · synthèse citée | 194 | 38 | 1 | Non classée | Écarter malgré 232 succès sur 240 |
| A+ · glossaire | Inconnu | Inconnu | Inconnu | Inconnu | Prévoir une comparaison |
| B · après correction valide | 191 | 35 | 0 | 160 / 12 = 13,33 à titre indicatif | Report pour seuil métier manqué |

**Branche 1, 30 décembre à 10 h, UTC−05:00.** EX-17 et sa fiche couvrent cet usage entre 09 h 30 inclus et midi exclu. La correction touche uniquement la notation d’une exception. B passe de 227 à 226 succès sur 240, soit 94,17 % au total et 87,5 % sur les exceptions. Le coût reste acceptable. Le critère métier est éliminatoire. Avant TR26, confirmer le parent R1, la version d’état, les droits, la configuration, le périmètre inchangé et les lots clos ou suspendus. Conserver R1 et toute proposition concurrente.

**G09 proposé en R2.** « Reporter le choix de B. Une exception supplémentaire a échoué. Demander au métier de revoir les annotations contestées puis de comparer le glossaire sur la même population. Ne pas substituer C tant que l’erreur critique subsiste. » Le commanditaire reste décideur. G10 doit indiquer le prochain examen et les pièces à revérifier.

**Branche 2, reprendre R1 séparément à 13 h.** EX-17 est expirée. Dès 12 h 00 exactement, elle ne peut plus fonder une nouvelle conclusion. Demander une attestation valide et suspendre l’avis affecté. Ne pas confirmer R2, ne pas rétablir automatiquement la recommandation initiale. Même prudence si le droit de lecture est retiré avant consultation. Cette variante ne modifie pas la branche de 10 h.

## 20B · Marchés des capitaux — rectifier sans antidater

**Mandat MC-01 du chapitre 9.** Préparer pour le responsable éditorial le rectificatif d’une note interne. Les valeurs de l’indice sont fictives. PB-02 recense les dépendances, PB-08 examine l’usage des données, PB-07 prépare le visa. Aucun ordre, aucune diffusion automatique.

| Instant du scénario | Connaissance disponible | Conséquence pour la note |
|---|---|---|
| Veille | Base 100 | Conserver la base de calcul |
| 08 h 55 puis note de 09 h | Première publication 102 | (102 − 100) / 100 = +2 %. Conserver cette vue historique |
| 09 h 10 | Correction à 99 pour le même instant de référence | (99 − 100) / 100 = −1 %. Écart de −3 points de pourcentage |

La date civile, le fuseau de la source et les heures de réception ne sont pas tous attestés dans MC-01. Garder ces lacunes visibles. Dans une simulation logicielle, créer des instants synthétiques explicitement identifiés. Distinguer publication, effet et réception. Une copie du même flux ne renforce pas la preuve.

**Comparaison.** Le recalcul déterministe et le visa éditorial suffisent. Une synthèse générée introduirait un risque d’explication non étayée sans bénéfice établi ici. Si le flux existe sur Kafka, demander au propriétaire comment identifier les deux éditions et leur filiation. En présence d’Entra ID, distinguer l’accès du rédacteur du droit de rediffusion. L’exercice ne suppose aucune connexion.

**G06 et G13.** Relier la valeur 102 à la phrase « hausse », au graphique et aux notes dérivées éventuelles. Identifier les destinataires autorisés et les confirmations encore absentes. Signaler les dérivés introuvables. Pour un incident suspecté, déclencher PB-11 et L25, puis réserver la reprise à L26. Un accusé de réception ne prouve pas qu’un lecteur a consulté la correction.

**G09 proposé.** « La valeur corrigée est 99, en baisse de 1 % par rapport à la veille. La première publication indiquait une hausse de 2 %. Retirer cette conclusion des versions en préparation. Faire viser le rectificatif et vérifier les droits avant redistribution. » Sans preuve de ces droits, maintenir le brouillon en local. Le responsable éditorial doit pouvoir reconstruire les deux calculs sans réécrire la note de 09 h.

## 20C · Relecture des réserves 17

| Réserve | Résultat de l’examen sur table | Ce qui reste à démontrer |
|---|---|---|
| F01 | Deux auteurs partent de R1. Le premier changement admissible crée R2, l’autre reste en conflit | AC01 avec écritures concurrentes et reprise après interruption |
| F02 | Source additionnelle hors périmètre. Suspendre par TR12 et TR16, rapprocher TR17 puis TR20, nouvelle demande distincte après admission pour TR13 | AC19 sans lecture prématurée ni double engagement |
| F03 | T07 appelle S01 et S05 sur pièces manuelles pour G08 | Vérifier que le repreneur trouve ces deux fiches sans agent |
| F04 | 10 h et 13 h produisent deux avis différents. La pièce G09 manquante est isolée | Refaire AC13 et AC20 à l’aveugle, plus le cas limite de midi |
| F05 | M admis à 09 h puis retiré à 09 h 01 ne peut être retenu à 09 h 02 | AC06 sur profils fictifs séparés, aucun appel |
| F06 | Retrait effectif à 10 h, restitution à 10 h 02, notification à 10 h 05. Exposition suspectée à traiter dès notification | AC22 avec dérivé introuvable et réserve maintenue |
| F07 | Annulation avant départ. TR12, preuve de non-départ, TR20 puis TR22. Un ordre tardif ne recrée pas de travail | AC21 avec solde intact, aucune tentative |
| F08 | Quatre choix 16G restent proposés | Consigner quatre actes distincts avec autorité, date, portée et réserves |
| F09 | Deux métiers examinés sur données fictives | Confirmation des métiers et rapprochement avec l’offre numérotée avant revendication de couverture complète |
| F10 | Aucun déploiement AWS étudié ici | Pour chaque future charge, contrôler 7C, 7F et 10C à la date de la décision |

**Contrôle de budget.** Deux demandes indivisibles de 15 minutes pour 20 disponibles. Une réservation admise laisse 5 minutes. La répétition reste sans effet. Si 6 minutes ont été consommées et l’arrêt confirmé, rendre 9 minutes donne 14 disponibles. La seconde demande attend encore. Sans preuve de fin, ne pas libérer par hypothèse.

## 20D · Décision et suites

- **Dès maintenant** — transmettre la conception à Devin pour une lecture et un plan de réalisation. Soumettre les options techniques du dépôt et le périmètre à l’architecte.
- **Avant le premier changement applicatif** — arbitrer les choix 16G concernés. Distinguer la version de distribution 0.65 de la base de méthode 0.60 de 16E. Documenter la compatibilité des compléments 16 à 20 avec le profil Labo interne v1. En l’absence de preuve, retenir l’activité affectée. Ne pas remplacer la version de méthode par le numéro du ZIP.
- **Avant qualification locale** — faire reprendre les deux cas par un tiers sans corrigé, collecter les preuves des 18 cas locaux, relever les divergences et traiter toute exposition ou attribution erronée. La simulation ici ne suffit pas à lever ces réserves.
- **Après qualification** — étudier séparément chaque extension AC15 à AC18 si la valeur et les autorisations le justifient.

**Repères pédagogiques.** La transcription fournie de la vidéo a guidé le choix de [mesurer le besoin](https://www.youtube.com/watch?v=DCLIByl1H8I&t=27s), de [réserver la décision humaine](https://www.youtube.com/watch?v=DCLIByl1H8I&t=9470s) et de [conserver les cas de régression](https://www.youtube.com/watch?v=DCLIByl1H8I&t=21634s). Les chiffres proviennent des exercices internes 9, 12 et 17. La transcription reste externe.

Lire ensuite le [mandat Devin](Passage_Devin_20.md) et le [plan de vérification](Plan_Acceptation_20.csv).
