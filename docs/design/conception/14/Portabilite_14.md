# 14 · Concevoir une distribution portable de l’Atelier

**v0.59 · 30 décembre 2026 · Architecture proposée pour revue**

**Recommandation.** Conserver le ZIP cumulatif comme dossier de conception. Pour une future diffusion aux équipes, préparer une édition de méthode sélectionnée explicitement. Le profil de l’entreprise et les dossiers de mandat suivent chacun leur propre cycle de vie. Le présent chantier décrit cette organisation sans créer de paquet installable.

## 14A · Périmètre de la distribution

L’inventaire joint porte exclusivement sur les 462 entrées de la v0.58, archives imbriquées comptées comme fichiers. Les empreintes concernent cette base. Les quatre nouveaux documents du chantier 14 et les modifications de navigation de la v0.59 sont donc hors inventaire.

| Traitement de conception | Nombre | Suite proposée |
|---|---:|---|
| Playbooks à extraire | 14 | Isoler méthode et conditions d’arrêt. Retirer les commandes et résultats de laboratoire. |
| Gabarits | 13 | Vérifier les champs et les références, puis copier un exemplaire vierge par besoin. |
| Catalogues communs | 11 | Qualifier les schémas, les dépendances et les renvois. |
| Module AWS | 4 | Ajouter seulement pour la revue de charges ou de services AWS. |
| Copies Markdown | 47 | Conserver la référence 6C. |
| Exercices identifiés | 61 | Isoler dans une édition de formation éventuelle. |
| Archives et formats écartés | 188 | Exclure de la sélection initiale. |
| Documentation restante | 124 | Consulter pour la conception et examiner au cas par cas. |

Les **42 entrées candidates** sont des sources de travail. Le classement documentaire repose sur le registre 6C, les chemins et les formats. Il ne garantit pas l’absence de contenu sensible. Les 81 scripts Python de la base restent hors sélection. La publication exige encore la rédaction des fiches opérationnelles, la revue des contenus et la qualification des adaptateurs.

## 14B · Organisation physique cible

Les chemins suivants sont proposés pour la conception. Les racines correspondent à des périmètres de stockage et de droits distincts.

| Racine proposée | Contenu | Autorité et évolution |
|---|---|---|
| methode/ | Manifeste de version, activités, profils, playbooks, gabarits, catalogues et contrats I01 à I12 | Responsable de la méthode, publication L27 |
| fournisseurs/aws/ | Socle et Lens 7C, dépendances 7F, contrôles locaux 10C | Référent AWS, date de revue et qualification de version |
| adaptateurs/ | Profils Claude Code, Copilot CLI, Copilot IDE et AgentCore, avec capacités requises et exclusions | Responsable de chaque environnement |
| entreprise/ | Grille de classification, solutions imposées, propriétaires, règles, références aux connecteurs et destinations | Autorités internes, validation par usage |
| mandats/{identifiant}/ | Index des révisions, références autorisées, réservations, décisions, livrables et relève | Responsable du mandat et détenteurs des droits |
| formation/ | Simulations expurgées, entrées et corrigés séparés | Responsable formation, hors contexte de travail par défaut |

La méthode publiée reste en lecture seule. Un dossier ne modifie jamais les gabarits communs. Les secrets, jetons, historiques de conversation et résultats d’entreprise restent exclus de la distribution. Seules les références recevables dans le périmètre destinataire peuvent circuler.

## 14C · Agents, compétences et playbooks

Un **profil** décrit une expertise, une **compétence** décrit un résultat attendu et un **playbook** guide la revue. Le profil n’accorde aucun droit. La matrice jointe rapproche les 17 activités du poste senior et l’extension X01 des guides, profils et gabarits de 6D et 7E. Elle sert à rédiger les futures fiches de compétences, sans supposer un agent autonome par activité.

**Exemple T09.** L’architecte veut comparer un glossaire et une recherche hybride. Le coordinateur sélectionne PB-06 et G07, demande les versions, les attendus et les droits du corpus, puis propose une expertise IA. Si les ensembles diffèrent, il suspend le classement et restitue les écarts. Le spécialiste peut préparer un avis. Le métier reste responsable des critères. Un incident déclaré ou suspecté donne priorité à PB-11 et L25.

**Contrat minimal d’une fiche.** Identifiant stable, version, finalité, entrées et sorties, dépendances obligatoires et facultatives, opérations permises, autorité, coût maximal, condition d’arrêt et scénario de qualification. Une référence manquante bloque l’activité dépendante. Une capacité facultative absente laisse la voie de travail restante à qualifier.

## 14D · Composer le profil de l’entreprise

1. Recueillir les décisions en vigueur auprès de leurs propriétaires. Distinguer « obligatoire », « disponible », « préféré », « interdit » et « inconnu ». Conserver la portée, la version et l’échéance.
2. Vérifier pour chaque geste l’intersection des droits du demandeur, de la délégation, de la source, de la destination et de l’environnement. Une préférence ne peut lever une interdiction. En cas de conflit entre prescriptions, suspendre le geste et demander arbitrage.
3. Choisir parmi les chemins admissibles selon la valeur métier, les critères de 7D et le coût complet. Documenter les exclusions. Refaire le contrôle à l’ouverture et avant restitution.
4. Enregistrer pour le mandat les versions retenues et les restrictions applicables. Réexaminer les droits courants même quand une ancienne version de la méthode reste utilisée.

**Exemple fictif.** Entra ID est imposé pour la connexion, Kafka local est disponible et le profil interdit la sortie des procédures internes. L’Atelier prépare la comparaison à partir de pièces locales autorisées. Il vérifie séparément les droits par ressource et l’usage des notifications Kafka. La préférence AWS ne permet aucun transfert. Une future autorisation limitée à des exemples synthétiques ne s’étend pas au corpus réel.

## 14E · Modèles et connecteurs

| Profil à renseigner | Champs spécifiques | Effet d’une information manquante |
|---|---|---|
| Modèle Bedrock ou futur fournisseur | Tâche, fournisseur, identifiant, version, profil, destinations principales et secondaires, traitement des traces, qualification L18, coût et échéance | Suspendre la route concernée. Étudier la voie sans modèle. |
| Source avec accès MCP ou autre adaptateur | Propriétaire, opérations, version, filtres, champs admis, identité, périmètre, durée, preuve de retrait et traitement des retours partiels | Limiter la revue à une pièce fournie et autorisée si elle suffit. |
| Outil à effet métier | Effet, autorité, limites, trace, confirmation, comportement en cas de statut inconnu | Rester en préparation. Une délégation L21 couvre seulement l’investigation. |

Le module documentaire AWS peut servir à évaluer une option sans accéder au cloud. La disponibilité d’un modèle ou d’un connecteur ne vaut pas habilitation. Le profil d’un second fournisseur réutilisera les mêmes critères avec ses propres preuves, ses propres destinations et son contrôle de réversibilité.

## 14F · Changer d’environnement sans perdre le mandat

| Cible envisagée | Entrée minimale | Contrôle distinct |
|---|---|---|
| Claude Code | Révision de travail et pièces admissibles | Portée du répertoire et instructions visibles |
| GitHub Copilot CLI | Mandat reconstitué et opérations du terminal autorisées | Contexte effectif du terminal et retours tardifs |
| GitHub Copilot IDE | Sélection de fichiers autorisée | Contexte de l’éditeur, documents ouverts et informations annexes |
| AWS AgentCore | Lot borné, délégation, réservation et échéance | Identité déléguée, isolement, destinations, interruption et reprise |

Ces lignes sont des exigences à éprouver par version. Elles ne présument aucune compatibilité native. Si l’adaptateur ne peut démontrer une limite indispensable, la voie reste indisponible pour ce mandat.

**Rejeu du chapitre 13.** À la fin de R1, conserver G01, G08, G09 et G10 dans le dossier. À la reprise, vérifier le titulaire et reconstruire les seules références admissibles. Si le terminal ne peut consulter le comparatif, garder l’avis en attente. Si les droits le permettent et que EX-17 est recevable, produire R2 sans altérer R1. B passe de 36 à 35 succès sur 40 exceptions. La méthode commune ne reçoit aucune de ces pièces. Une leçon expurgée suit L19 et L06.

## 14G · Versions, migration et retour arrière

**Manifeste proposé pour chaque édition.** Indiquer la version de méthode, la date, le responsable, les identifiants des composants et leurs empreintes, les interfaces requises, les versions compatibles démontrées, les exclusions, les notes de migration et les preuves de revue. Le dossier de mandat conserve à part la combinaison effectivement utilisée. La version du ZIP de conception n’établit aucune compatibilité logicielle.

| Changement | Action avant adoption | Retour possible |
|---|---|---|
| Correction éditoriale sans effet sur la décision | Comparer le texte et vérifier les renvois | Restaurer l’édition admissible antérieure |
| Critère, règle ou modèle modifié | Identifier les mandats touchés, rejouer les témoins et rouvrir les conclusions dépendantes | Revenir à un profil toujours qualifié ou suspendre |
| Contrat incompatible | Préparer une copie de travail, rapprocher les champs et faire approuver les pertes éventuelles avant migration | Conserver la dernière révision recevable en lecture limitée |
| Retrait de droit ou de destination | Appliquer immédiatement la restriction aux deux éditions et aux dérivés | Aucun retour vers un droit retiré |

**Risque observé pendant l’inventaire.** Une sélection par seul nom de fichier faisait converger deux exemplaires de profils.csv vers la même destination. Le périmètre des catalogues candidats a été limité aux sources de conception retenues. Les 42 destinations proposées sont distinctes. Les renvois internes des futurs fichiers extraits devront être adaptés avant diffusion.

## 14H · Qualification et sortie de conception

La feuille de qualification contient quatorze cas à jouer. Les contrôles documentaires réalisés ici vérifient les empreintes Markdown, la présence des références, la couverture des activités et l’unicité des destinations proposées. Les colonnes de verdict restent vierges pour la revue humaine.

**Premier exercice proposé.** Assembler sur papier le profil interne sans modèle, reprendre SIM-12-01 avec des droits réduits, puis simuler la modification du profil de secours AWS. Le lecteur doit distinguer les activités encore permises, les pièces à retenir et l’autorité de reprise. Une perte de réserve, une copie de mandat diffusée avec la méthode ou une permission étendue bloque la publication de la composition concernée.

**Statut.** Aucune installation, aucun adaptateur actif et aucun changement aux systèmes de l’entreprise. Le ZIP cumulatif reste un dossier de conception pour revue.
