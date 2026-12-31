# Mandats et isolation locale · v0.18

> **Laboratoire historique.** Les commandes illustrent une expérience antérieure. La revue 6B se déroule sur dossier, sans exécution.

**Chantier 1 sur 5 · Atelier supervisé · Données synthétiques exclusivement**

Chaque mandat porte une décision, un responsable, un périmètre, une période et un ensemble de pièces. Le lecteur prépare le contexte d’un seul dossier par appel. Il ne lance ni modèle, ni connecteur, ni playbook métier. Les noms Alice et Bob représentent des acteurs fictifs.

## 1 · Essayer les deux mandats

Extraire l’archive. Depuis sa racine, utiliser Python 3.9 ou supérieur. Sans date explicite, le lecteur utilise le fuseau America/Toronto de la base de fuseaux du système. Une date explicite permet de rejouer l’exercice.

    python3 atelier.py --mandat D01 alice 2026-12-29
    python3 atelier.py --mandat-json D02 bob 2026-12-29
    python3 atelier.py --mandat D02 alice 2026-12-29
    python3 -m unittest test_mandats

| Essai | Attendu | Ce qu’il faut vérifier |
|---|---|---|
| D01 avec alice | Revue des blocages uniquement | L’incident INC-SIM-01 limite la suite à PB-11, PB-08 et PB-07. Aucun pilote autorisé. |
| D02 avec bob | Une question sur le succès | Le seuil de cinq minutes de D01 ne doit pas être importé. Le champ plan vaut null. |
| D02 avec alice | Refus et code de sortie non nul | Aucune pièce ou question du dossier ne doit être exposée. |
| D01 au 1er avril 2027 | Refus | Le premier jour exclu est bien appliqué. |

Consulter exemples_mandats pour comparer les sorties JSON et Markdown. Ces copies sont des exemples de restitution. Elles ne servent pas d’entrées au moteur.

## 2 · Ce qui appartient à un mandat

| Objet | Contenu | Responsable proposé |
|---|---|---|
| mandats/registre.json | État, version, période, empreinte du manifeste et autorisations de préparation par acteur | Administrateur du laboratoire |
| mandats/D01/mandat.json | Décision, décideur, responsable, contexte, exclusions, blocages, parcours et empreintes des pièces | Architecte du mandat |
| P1.json | Métadonnées d’une preuve sans parent | Propriétaire de la source |
| R1.json | Résultat rattaché à au moins une preuve locale | Responsable de l’essai |
| A1.json | Décision reliée à une preuve ou à un résultat local | Décideur habilité à confirmer |

Les identifiants P1, R1 et A1 sont intentionnellement identiques dans les deux dossiers. Leur identité complète inclut dossier, version du mandat, identifiant de pièce et version de pièce. Les champs source et resume sont descriptifs. Ils ne déclenchent aucune ouverture de lien. Les pièces constituent un sous-ensemble pédagogique, indépendant des anciens jeux PB-06 et PB-13.

## 3 · Entretien avant planification

1. Quelle décision faut-il éclairer, qui en répond et qu’est-ce qui est exclu ?
2. Quelles solutions sont imposées, préférées ou interdites ? Documenter le propriétaire, les adaptations possibles et les contraintes de sortie.
3. Quelle classification couvre les sources et les données dérivées ? Quelles destinations sont admises pour chaque finalité ?
4. Quel indicateur et quel seuil permettront de juger le résultat ? Quelle erreur impose un arrêt ?
5. Quelles pièces sont utilisables dans ce dossier et à cette date ? Quels incidents ou décisions limitent le mandat ?

Une réponse contextuelle absente ou nulle ouvre une question. Une classe technique inconnue ou une pièce incompatible entraîne un refus global. Les champs de contexte sont déclaratifs. Une phrase comme « à confirmer » sera considérée comme remplie. Utiliser null pour toute réponse inconnue. Le profil AWS du plan décrit la cible envisagée. La seule destination du contexte de préparation reste atelier-local.

## 4 · Règles du lecteur

Le lecteur vérifie le registre, la période et l’acteur avant de charger le manifeste du dossier. Il compare les empreintes SHA-256 aux valeurs référencées, vérifie le rattachement, l’état, la période, la classe et la destination, puis contrôle la filiation des pièces. Un fichier absent, substitué ou un parent extérieur fait échouer l’ensemble. Un fichier non déclaré est ignoré. Les dates de début sont incluses et les dates de fin exclues.

| Situation | Réponse au futur orchestrateur |
|---|---|
| Refus | Sortie en erreur, sans contexte partiel. Demander une vérification au responsable. |
| Questions ouvertes | Présenter les questions et conserver les blocages. Aucun plan. |
| Blocages déclarés, contexte complet | Produire uniquement le parcours de revue d’incident. Ce premier profil traite les blocages comme des incidents. |
| Contexte complet, aucun blocage | Produire le plan local à partir du parcours déclaré. Une revue humaine reste nécessaire. |

Les blocages sont déclarés dans le manifeste. Le lecteur ne les extrait pas des textes. Toute levée exige une nouvelle revue documentaire et une version mise à jour. Une pièce signée ou un ADR ne peut pas être authentifié par ce prototype.

## 5 · Préparer un nouveau mandat fictif

Travailler dans une copie de laboratoire. Le premier appel refuse d’écraser un dossier existant.

    python3 preparer_mandat.py creer D99

Renseigner mandats/D99/mandat.json, le plan et les réponses. Reprendre la structure d’une preuve de démonstration en créant une pièce propre à D99. Par exemple, pour un identifiant P3, créer P3.json, renseigner dossier D99 et mandat_version 1.0, déclarer dans pieces la clé P3 avec une chaîne vide comme valeur provisoire. Fixer les périodes et limiter les contenus aux métadonnées synthétiques. Ne pas recopier une preuve de D01.

    python3 preparer_mandat.py proposer D99

La commande écrit proposition.json avec les empreintes recalculées et affiche l’empreinte de cette proposition. Elle refuse d’écraser une proposition existante. Elle ne donne aucun droit. Après revue du contenu, l’administrateur du laboratoire archive l’ébauche, copie les octets de proposition.json vers mandat.json et ajoute dans le registre une entrée D99 calquée sur la structure de D02 avec sa propre période, son acteur, sa version et l’empreinte affichée. Contrôler le résultat avec un acteur admis et un autre refusé. Refuser tout changement dont la provenance n’a pas été vérifiée.

## 6 · Frontière de confiance

Ce prototype assure une isolation logique à l’entrée des commandes --mandat et --mandat-json. Il suppose des fichiers stables, un registre de confiance et un poste supervisé. Toute personne disposant des fichiers peut les lire directement, modifier le registre, choisir un nom ou rejouer une date. Les anciens appels PB-01 à PB-14 ne passent pas par ce lecteur. Les sorties exportées restent à protéger séparément.

Avant toute donnée réelle, prévoir l’identité authentifiée côté serveur, l’horloge de confiance, le contrôle des droits par ressource à chaque action, un stockage cloisonné, un journal d’audit, une politique de rétention et l’isolation des outils. Réévaluer la classification et les destinations lors de chaque changement de finalité. Aucun partage intermandat n’est prévu ici, y compris pour les leçons PB-14.

Le chantier suivant pourra utiliser le JSON comme entrée pour proposer un parcours. Le contexte devra être revérifié avant chaque opération et le plan ne devra conférer aucun droit supplémentaire.
