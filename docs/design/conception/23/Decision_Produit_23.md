# 23 · Décision proposée pour la première version de l’Atelier

31 décembre 2026 · v0.68 · Étude sur pièces en réponse au mandat 22F. Analyse réalisée ici, sans séance Devin, installation ni essai technique. Les décisions 16G et les verdicts 16F restent ouverts.

## 23A · Décision en une page

**Livrer une méthode portable à deux architectes.** Le premier cadre un mandat, rassemble les pièces admissibles et construit un avis. Le second doit pouvoir reprendre la décision contestée à partir du dossier seul, sans conversation ni dépendance à l’outil du premier. Un dossier incomplet doit rester reconnaissable comme tel.

**Choix proposé pour le premier essai.** A, compétences Agent Skills et dossier lisible directement. Un point d’entrée « Reprendre un mandat » mobilise quatre activités, cadrer, comparer, contredire et transmettre. L’architecte conserve la conduite du parcours. Une seule distribution de la méthode est maintenue. Les outils futurs s’y raccordent sans modifier la définition d’une preuve.

**Pourquoi ne pas intégrer AI-DLC dès le départ ?** La difficulté démontrée par l’exercice 17 est une pièce G09 manquante. Une liste explicite des pièces attendues, de leur statut et de leur provenance permet déjà à un humain d’identifier ce défaut. Ce cas seul ne démontre aucun besoin de moteur. Une compétence peut demander le contrôle, sans garantir son exécution.

**Meilleur argument pour B.** Une équipe qui interrompt régulièrement ses travaux peut manquer un jalon, oublier le réexamen d’un dérivé ou reprendre sur la mauvaise révision. AI-DLC permet de configurer des étapes et contrôles. Choisir B si le même défaut survient au moins deux fois sur trois dans A, disparaît sur les trois reprises B et si B satisfait les autres limites sans créer une deuxième source de vérité. Ce seuil exploratoire proposé ne qualifie pas le produit pour des données réelles.

**Quand choisir C ?** Si un environnement BMAD existe ou si plusieurs équipes ont besoin d’un canal commun pour installer, mettre à jour et retirer des modules, comparer C au mode direct. Exiger un retrait sans perte du dossier et mesurer le temps de maintenance. Aucun déploiement BMAD dans l’entreprise n’est présumé.

**Limite de portée.** Le premier essai est une répétition manuelle locale. Une exécution réelle dans Claude Code, Copilot CLI, AI-DLC ou BMAD exige un profil d’évaluation autorisé distinct. Le profil 16E n’admet ni modèle, ni destination externe, ni connecteur actif. Un fichier local ne prouve pas que l’inférence est locale. Toute garantie d’accès, de traçabilité ou de concurrence qui manque doit être traitée avant l’usage correspondant.

## 23B · Ce que contient le produit minimal

Les chemins ci-dessous décrivent la cible. Aucun de ces composants exécutables n’est installé par l’archive.

| Ensemble | Fichiers proposés | Responsable et rythme |
|---|---|---|
| Méthode | methode/manifest.md, fiches SKILL.md pour cadrer, comparer, contredire et transmettre, gabarits G01, G08, G09, fiche de relève | Responsable méthode. Lier chaque activité à ses fiches S et à leurs versions. Toute modification d’un critère impose une régression |
| Contenu fournisseur | fournisseurs/aws/references.csv et limites.md | Référent AWS. Versionner chaque source, sa date de revue et ses conditions d’emploi. Ce contenu reste facultatif pour un dossier sans AWS |
| Profil entreprise | profil/contraintes.md et autorites.csv | Responsables métier, données et sécurité. Distinguer obligatoire, autorisé, inconnu et interdit. Recenser Kafka, Entra ID et Bedrock uniquement sur preuve, sans secrets |
| Dossier du mandat | mandat/index.csv, R1/G01.md, R1/G08.csv, R1/G09.md si disponible, releve.md, revisions.csv | Titulaire du mandat. Séparer faits et avis, identifier chaque révision et sa filiation, conserver le dernier pointeur admis et les réserves |

**Contrat de relève proposé.** Pour chaque pièce, porter l’identifiant, la révision, le rôle attendu, la référence autorisée, la date de constat, la période de validité, l’usage, les dépendances et le statut. Distinguer « présent », « absent », « périmé », « accès refusé » et « reconstitué ». Employer une référence neutre si le nom révèle une préférence. Ne pas signaler une pièce à une personne qui ne peut même pas connaître son existence. Une autorisation ne se transmet jamais par copie du dossier.

Exemple synthétique, visible du titulaire seulement. La ligne « G09, R1, absent, avis initial inconnu, demander la pièce » ne devient pas « approuvé » lors de l’ajout du complément du chapitre 20. Ce complément reçoit une référence distincte et le statut « reconstitué ». La fiche de relève de l’exercice 17 porte le nom G10. Ne pas la confondre avec le gabarit G10 de trajectoire en 7E.

**Adaptateurs.** Claude Code et Copilot CLI peuvent différer sur la découverte des compétences, les chemins, l’activation et les permissions. N’y mettre que la correspondance des activités, les instructions d’invocation et les limites testées. Pour retirer un adaptateur, désactiver ses points d’entrée, retirer les droits associés, puis ouvrir le dossier sur une copie autorisée sans l’hôte et vérifier pièces, réserves et statut des actes. Les fichiers de session et caches restent hors remise.

## 23C · Comparaison de capacité

La [matrice détaillée](Capacites_ABC_23.csv) distingue quatre niveaux. N indique une primitive native documentée, C une transformation configurable proposée, D un contrôle applicatif à développer ou à intégrer si la garantie est requise, ? une capacité non établie. La présence d’une fiche ne prouve pas un comportement correct. Les douze fiches sont de la méthode propre à l’Atelier. Les douze contrats portent sur des garanties distinctes.

- A utilise la [spécification Agent Skills](https://agentskills.io/specification). Le dossier est conduit manuellement. Coût initial faible, exposition aux oublis à mesurer.
- B ajoute le [graphe d’étapes et les règles AI-DLC](https://github.com/awslabs/aidlc-workflows/blob/main/docs/harness-engineering/00-overview.md). Coût initial supérieur pour configurer la reprise, tester les contrôles et maintenir les correspondances. Seul le dossier porte la révision métier.
- C ajoute le [cycle des modules BMAD](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/customize/add-modules.md). Coût supplémentaire de préparation du module et de vérification de son retrait. Un module installé n’apporte pas à lui seul un contrôle d’habilitation.

Les références de fichiers et leurs empreintes proviennent de l’inventaire 22. Elles identifient les pièces étudiées, sans garantir une version installable homogène. Pour un essai réel, figer les versions complètes et les politiques des hôtes. Aucune donnée de coût réel n’est disponible.

## 23D · Deux parcours sur pièces

| Moment et acteur | Entrée et contrôle | Décision attendue et preuve à recueillir |
|---|---|---|
| GP · titulaire | G01 et G08 R1, droits et couverture. G10 mentionne G09 absente | Recalcul possible, accord inconnu. Montrer l’index incomplet. B obtient 191/200 et 36/40. C conserve une erreur critique |
| GP · deuxième architecte | Recevoir le projet G09 reconstitué sur branche séparée après contrôle I03, I05 et I11 | Rapprocher le projet des chiffres sans le présenter comme une signature. Conserver la provenance du complément |
| GP · métier, 10 h UTC−05:00 le 30 décembre 2026 | EX-17 et portée valides. Réduire d’un seul succès les exceptions | B donne 35/40 et 226/240. Reporter, même si le surcoût de 160/12 reste sous 15 CAD. Produire un projet R2, conserver R1. TR26 exige un parent courant et un contrôle de concurrence |
| GP · repreneur, midi puis 13 h | Deux reprises indépendantes de R1, intervalle clos à gauche et ouvert à droite | Dès midi, attestation expirée. Suspendre l’avis affecté et demander une pièce valide. Aucune nouvelle conclusion confirmée. Conserver les motifs de refus |
| MC · analyste, 09 h | Base 100, première publication 102. Conserver ce qui était connu à 09 h | +2 %. Conserver édition et date de publication. L’heure de réception reste à confirmer |
| MC · analyste, 09 h 10 | Correction à 99 pour le même instant de référence | −1 %, écart de −3 points. Revoir le mot « hausse » et les dérivés. Relier les deux éditions sans antidater |
| MC · responsable éditorial | Droit de rediffusion non établi, visa à demander | Garder le rectificatif en projet. Aucune diffusion. Recenser les destinataires et les confirmations manquantes sans les inventer |

Dans ce tableau B et C désignent les solutions du scénario GP. Les variantes de distribution A, B et C sont évaluées chacune avec les mêmes solutions. Une revue sur table constate la décision attendue. L’absence effective d’envoi, les écritures atomiques et le filtrage des traces devront être prouvés par des tests techniques séparés.

## 23E · Risques et essai réversible soumis à décision

| Risque | Prévention proposée | Indice d’échec et retrait |
|---|---|---|
| Double orchestration | Un seul responsable d’avancement et un pointeur de révision métier | En cas de désaccord, suspendre, rapprocher les versions et revenir au dossier manuel |
| Perte de contexte | Remise minimale avec index, historique et prochaine question | Si une réserve disparaît, isoler la copie et répéter sans historique |
| Permission implicite | Revérifier acteur, objet, classe, usage, cible et instant | Retenir la sortie. En cas d’exposition suspectée appliquer PB-11 et L25, puis L26 avant reprise |
| Mise à jour d’une dépendance | Figer les versions et comparer sur copies fictives | Si lecture ou retrait échoue, restaurer la copie et la version compatibles, désactiver l’adaptateur |

**Essai 0.** Deux personnes, une séance proposée de 45 minutes. Préparer des entrées filtrées, sans les chapitres de correction. Le premier architecte établit la fiche de relève en 15 minutes. Le second dispose de 20 minutes sans historique. Réserver 10 minutes au rapprochement avec le corrigé. Ne remettre au contre-expert indépendant ni préférence ni conclusion dans un titre. La vérification à l’aveugle précède la communication du G09 reconstitué.

**Ensuite, seulement si autorisé.** Utiliser le [registre vierge](Essai_Reprise_23.csv) pour les trois répétitions par cas et par variante, avec témoin manuel, ordre alterné et mêmes pièces. Enregistrer les hôtes et versions, les différences de modèle, le temps initial, le temps de reprise, les omissions et les preuves. Une absence de mesure reste vide. La séance initiale sert à corriger le protocole et ne compte pas comme série comparative.

Exiger les bons résultats sur les quatre cas, aucun acte inventé, aucune exposition, aucune suppression de version et aucune réserve critique perdue. Écarter la variante touchée jusqu’à correction. Une répétition en défaut sur les droits ne peut être compensée par la vitesse. Comparer ensuite les médianes et le temps d’administration. Un moteur n’est justifié que par un gain ou un défaut résolu observé. Un risque commun aux trois variantes doit être traité à la frontière applicative. Préserver les 18 essais locaux et quatre extensions de 16F. Les évaluations de méthode ne les remplacent pas.

**Références.** Les repères de la transcription et de la vidéo en 22C s’appliquent au protocole, notamment la [supervision humaine](https://www.youtube.com/watch?v=DCLIByl1H8I&t=9470s) et l’[évaluation du résultat](https://www.youtube.com/watch?v=DCLIByl1H8I&t=21245s). Pour une seconde opinion, utiliser la [contre-revue Devin](Contre_Revue_Devin_23.md).
