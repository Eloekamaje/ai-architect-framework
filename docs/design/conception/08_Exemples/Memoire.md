# Mémoire des mandats · v0.21

> **Laboratoire historique.** Les commandes illustrent une expérience antérieure. La revue 6B se déroule sur dossier, sans exécution.

## Prise en main

La version livrée contient un registre SQLite prérempli. Les exemples supposent un terminal Bash dans le répertoire extrait et Python 3.9 ou ultérieur. Les dates explicites rejouent une simulation. Sans date, les consultations utilisent le calendrier de Toronto.

    python3 atelier.py --memoire D03 clara 2026-12-29
    python3 atelier.py --memoire-json D03 clara 2026-12-29
    python3 atelier.py --memoire-plan D03 clara 2026-12-29
    python3 atelier.py --memoire-historique D03 clara 2026-12-29 R01
    python3 atelier.py --memoire D03 clara 2027-01-29

Le premier appel correspond à memoire/Revue_D03.md. Le troisième reproduit memoire/Plan_D03.json. Le quatrième indique deux versions de R01, sans restituer les anciens textes. Le dernier retire TR-01, dont le visa est échu, ainsi que la fiche de coût F01, déjà périmée. Les commandes --orchestrer et --deleguer de la version précédente restent indépendantes. Choisir explicitement --memoire-plan pour tenir compte des précédents. Les exports stockés sur disque sont des instantanés.

## Périmètre et modèle

Le composant connaissances.py réutilise le lecteur de mandats et le planificateur déterministe. Les six valeurs de famille sont institutionnelle, mandat, decisionnelle, technique, risque et experience. Chaque fiche a un dossier, un identifiant local, une version entière croissante, un sujet, une position normalisée, un texte, une limite et des preuves locales. Chaque écriture fixe l’auteur déclaré, la date, la version du mandat, la classe, l’usage, la destination et les empreintes des pièces. Les références sont rattachées au dossier courant.

Le fichier memoire/registre.sqlite contient la table fiches, avec une clé composée de dossier, id et version. La lecture locale sélectionne toujours le dernier état. Les opérations applicatives ajoutent une nouvelle ligne sous transaction. Les déclencheurs refusent UPDATE et DELETE ordinaires. Le dispositif ne protège pas contre une personne qui administre directement les fichiers. Pour protéger la confidentialité, ne jamais distribuer la base ou le répertoire complet à un destinataire réel.

## Ajouter et retirer une fiche

Travailler sur une seconde extraction de démonstration. La commande suivante ajoute la version 3 de R01 et renvoie son empreinte.

    python3 atelier.py --memoire-ajouter D03 clara 2026-12-30 < memoire/revision_exemple.json
    python3 atelier.py --memoire-historique D03 clara 2026-12-30 R01

Une seconde tentative identique doit échouer. Pour une nouvelle fiche, partir du JSON d’exemple avec un nouvel id, la version 1 et une ou plusieurs références du mandat. Une révision conserve sujet et famille. Pour un retrait, ajouter la version suivante avec etat égal à retiree et documenter le motif de retrait dans texte. L’identifiant devient terminal. Sa disparition de la vue courante ne supprime pas les anciennes lignes. La durée de conservation physique reste à définir en entreprise.

Une fiche locale est candidate. Sa création ne valide pas un ADR, un contrôle ni une politique. Une simulation n’est jamais promue automatiquement au rang de standard. Les conclusions d’un retour PB-14 sont transcrites manuellement, après contrôle des pièces. Les seules valeurs autorisées pour etat à l’écriture sont candidate et retiree.

## Partage intermandat

Dans memoire/politique.json, le coordinateur du laboratoire distingue les contributeurs, les autorités, les tests prédéfinis, les admissions côté cible et les autorisations datées. Une ligne d’autorisation vise une version précise de la leçon privée et un test rédigé séparément. Les empreintes du test, de la fiche et du manifeste cible sont contrôlées. La destination, la classe et l’usage sont limités à l’atelier synthétique. Une autorité distincte de l’auteur et du lecteur doit être déclarée.

Avant d’ajouter une autorisation, faire approuver le texte expurgé et vérifier qu’aucun nom, identifiant d’origine, mesure privée ou passage de source n’y subsiste. L’expurgation est humaine. Le moteur ne détecte pas qu’un texte autorisé a été mal expurgé. Il réexamine les habilitations de la source et de la cible à chaque consultation. Le coordinateur local lit les deux dossiers pour cette vérification. Le destinataire ne reçoit que le test prévu, sa limite, son code de risque et les étapes concernées. Une suspension du pilote source n’autorise pas sa reprise. Elle permet seulement de proposer un exercice de contrôle approuvé séparément.

Si la leçon change, si sa preuve disparaît, si sa position devient contradictoire ou si le visa arrive à échéance, le test disparaît du prochain calcul. En cas de retrait urgent, le responsable du registre passe etat à retiree dans l’autorisation concernée et recense les exports déjà diffusés. Les anciennes copies ne sont pas effacées à distance. Le kit ne propose pas d’interface d’approbation humaine authentifiée.

## Contradictions et revue

Deux positions différentes pour un même code sujet dans un dossier sont signalées pour arbitrage. Les deux textes restent visibles localement. Employer le même code pour la même question et préciser l’opération, le segment et le périmètre en cas de variantes. L’analyse ne comprend pas les synonymes et peut signaler à tort deux solutions complémentaires. Le plan enrichi indique les arbitrages, sans choisir de position. La suspension ou l’entretien incomplet garde priorité. Les experts ne reçoivent aucune fiche supplémentaire automatiquement.

## Reproductibilité et exploitation

    python3 -m unittest test_connaissances
    python3 -m unittest discover -p 'test_*.py'
    python3 test.py
    python3 tests_parcours.py

Les tests de mémoire utilisent des copies temporaires. Pour recréer la démonstration dans une extraction séparée où le fichier SQLite est absent, lancer python3 atelier.py --memoire-init. L’initialisation refuse un fichier existant. Elle utilise memoire/demo.json et ne restaure pas les ajouts personnels. Conserver une sauvegarde cohérente avant de remplacer un environnement.

## Limites

Identités, visas et dates sont simulés. Le poste, le code et les fichiers de politique sont supposés de confiance. Les empreintes vérifient une correspondance de contenu, sans authentifier le signataire. Les modifications concurrentes du registre de mandats et du fichier de politique ne sont pas transactionnelles avec SQLite. Garder les fichiers stables pendant chaque exercice. Les données ne sont pas chiffrées par ce module. Aucun connecteur, appel à un modèle, transfert réseau, moteur vectoriel ou effacement réglementaire n’est présent. Ne pas utiliser sur des données réelles.
