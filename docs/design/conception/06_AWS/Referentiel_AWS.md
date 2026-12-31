# Architecture IA · Contrats portables et référentiel AWS

**Révision 7F** — Contrôler le socle, les deux Lens et les changements de service indépendamment. Ne pas déduire la stabilité des pratiques de leur seul identifiant. Voir la section 7F du sommaire de conception.

**Révision 7C du 30 décembre 2026.** Pour les identifiants actuels, ouvrir la matrice et le registre 7C depuis le sommaire. Les exemples antérieurs restent associés à leur édition et demandent un rapprochement par intention avant réemploi.

## Fiche de couverture à joindre par option AWS

| Référentiel | Condition | État documentaire initial |
|---|---|---|
| Socle Well-Architected | Charge AWS étudiée | Inventaire 7C disponible. Applicabilité et preuves à établir. |
| Generative AI Lens | Génération envisagée | Index disponible, applicabilité et preuves à vérifier. |
| Agentic AI Lens | Autonomie envisagée | Index disponible, périmètre des outils et preuves à vérifier. |

Pour chaque question, consigner édition, variante, justification d’inclusion ou d’exclusion, preuve datée, réserve, responsable et condition de reprise. Hors AWS, évaluer l’option selon les contrôles internes et le contexte local. Une question inconnue reste ouverte.

> **Laboratoire historique.** Les commandes illustrent une expérience antérieure. La revue 6B se déroule sur dossier, sans exécution.

**Édition 0.23.1 · 29 décembre 2026 · Revue proposée au 29 janvier 2027**

## Réponse d’architecture

Vérifier les choix techniques dans les sources primaires AWS en vigueur pour la charge, la région et la version réellement utilisées. Soumettre les contrôles aux contraintes internes et consigner les preuves. Un guide AWS et une décision de l’entreprise ont des portées distinctes.

| Référence | Usage | Limite |
|---|---|---|
| [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/userguide/lenses.html) | Socle de la revue d’une charge AWS | Utiliser les deux volets du socle dans 7C |
| [Generative AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/generative-ai-lens.html) | 29 questions, 51 pratiques indexées | [Révision documentaire du 19 novembre 2025](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/document-revisions.html) |
| [Agentic AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentic-ai-lens.html) | 40 questions, 146 pratiques indexées | [Publication du 10 juin 2026](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/document-revisions.html) |
| Politiques et décisions internes | Habilitations, classification, régions, destinations, fournisseurs, solutions locales et dérogations | Demander les versions valides. En cas de conflit, suspendre le choix affecté et instruire PB-13. |


## Sélection des référentiels

AWS confirme que le socle est appliqué par défaut dans WA Tool. Les sections « Lens availability » des deux guides IA renvoient à des fichiers à télécharger et importer. Relever d’abord le nom et la version de la Lens disponible pour l’organisation. Si celle attendue manque, faire examiner le JSON par le responsable de l’outil avant importation. Conserver la preuve de sélection et la révision. Aucun import AWS n’a été exécuté ici.

## Utiliser la grille

Ouvrir Revue_AWS_v0.23.1.html localement. Choisir la cible et filtrer par pilier, playbook ou expert. Cliquer sur un identifiant de question ou de pratique pour relire sa source. Pour chaque pratique applicable, renseigner la référence d’une pièce, le responsable et la date. Justifier toute exclusion. Pour un écart, enregistrer une référence vers le plan d’action de PB-07. Exporter le JSON avant de fermer. L’import refuse une grille d’une autre empreinte. Réexaminer et migrer les décisions validées manuellement lorsque le référentiel évolue.

Le registre inventorie les identifiants BP des deux fichiers JSON, en excluant les choix « aucune ». Chaque preuve proposée est définie au niveau de la question, pas de chaque BP. Les associations aux playbooks sont des choix locaux de travail, pas une correspondance certifiée par AWS. Le statut saisi reste déclaratif. Le total des références renseignées ne mesure pas la conformité. Aucune mesure ne valide une pratique à elle seule.

## Exemples de parcours

- D03 est une consultation documentaire générative. Revoir le socle et la Generative AI Lens. L’utilisation d’agents par l’architecte ne suffit pas pour attribuer une autonomie à cette cible.
- Si la cible choisit également des outils, préparer la vue combinée. Examiner l’identité de l’agent, la portée des délégations, les budgets et le retour à l’humain. Évaluer l’assistant d’architecture lui-même dans un autre dossier.
- Pour Kafka et Entra ID, distinguer accès au modèle, habilitation documentaire, version de la projection et retrait en session. Rejouer TR-01. Ne retenir une substitution AWS qu’après comparaison avec l’existant et accord sur les flux.

Depuis le répertoire extrait, lancer les commandes suivantes.

    python3 atelier.py --aws-revue generation 2026-12-29
    python3 atelier.py --aws-revue generatif-agent 2026-12-29 PB-05
    python3 atelier.py --aws-revue agent 2027-01-29
    python3 atelier.py --contrats
    python3 -m unittest test_cadre_aws

La vue agent seule isole la Lens agentique pour l’étude. La date de revue est une proposition de l’atelier. Une date dépassée marque la vue comme échue. Elle n’interdit pas à elle seule d’exécuter les commandes historiques.

## Contrat portable du chantier 5B

portable/capacites.json est produit depuis catalogue.csv, les profils de délégation, les contrôles de référence et les guides internes. Il relie 14 playbooks, 11 rôles, les compétences, entrées, sorties, restrictions, preuves et identifiants AWS. REX a une mission de contre-revue transversale. Chaque rôle responsable reste proposé et soumis au mandat. Une référence de rôle ne crée pas de droit. Les profils Claude, GitHub Copilot et AgentCore devront appliquer ces règles au niveau de leur propre exécution. Jusqu’à cette vérification, aucune compatibilité de sécurité n’est présumée.

## Maintenir la référence

1. PB-12 relève les évolutions. Comparer les [fichiers génératifs](https://github.com/aws-samples/sample-well-architected-custom-lens/blob/main/generative-ai-lens/generative-ai-lens.json) et [agentiques](https://github.com/aws-samples/sample-well-architected-custom-lens/blob/main/agentic-ai-lens/agentic-ai-lens.json) publiés par AWS. Les révisions des guides peuvent évoluer indépendamment. Les empreintes du 29 décembre, les identifiants de blobs Git et les liens sont consignés dans referentiel/base.json. Les champs schemaVersion ne sont pas des dates de publication.
2. Enregistrer les deux fichiers candidats hors du répertoire des mandats. Comparer localement en remplaçant les chemins ci-dessous. Le comparateur signale les questions et pratiques ajoutées, modifiées ou supprimées ainsi que le périmètre de reprise. Un fichier réordonné peut nécessiter une revue sans changement de contenu par question. Un format inconnu bloque la comparaison.
3. Vérifier les annonces et la documentation de Bedrock, AgentCore, IAM et des services réellement employés, y compris disponibilité régionale, limites et retraits. Une annonce produit peut nécessiter une revue même sans changement des Lens.
4. Pour un changement pertinent, ouvrir une proposition PB-12, affecter un propriétaire et réexaminer les tests PB-06, PB-07 et PB-08. Conserver la version précédente et la décision PB-13. Après approbation seulement, mettre à jour la base, les correspondances et les dates dans une nouvelle version. Régénérer les sorties et rejouer les tests avant publication.

    python3 atelier.py --aws-ecarts generative /chemin/generative-ai-lens.json
    python3 atelier.py --aws-ecarts agentic /chemin/agentic-ai-lens.json

La surveillance hebdomadaire configurée dans ChatGPT est distincte du kit hors ligne. Elle propose des correctifs et ne met pas à jour silencieusement le poste, le registre ou un compte AWS. Les fichiers source JSON complets des Lens ne sont pas redistribués. Les révisions approuvées restent un acte humain.
