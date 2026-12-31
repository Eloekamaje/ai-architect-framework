# Revue d’ensemble · Atelier v0.17

**Avis — Utilisable en atelier supervisé sur données fictives.** Les quatorze playbooks sont présents. La chaîne de preuves et la séparation des mandats restent à valider avant une orchestration sur données d’entreprise.

## Périmètre et méthode

Revue documentaire du catalogue, des guides, de la ligne de commande et des exemples locaux. Les six missions viennent de la reformulation de l’offre senior nº 36706 dans Metier.md. Le texte original de l’annonce n’a pas été vérifié. Le mandat de portefeuille est une extension distincte. Les tests locaux vérifient les comportements programmés. Aucune infrastructure bancaire ni charge AWS réelle n’a été examinée.

| Mission | Playbooks | Éléments disponibles | Preuve encore à obtenir |
|---|---|---|---|
| M1 · Concevoir | 01, 02, 04, 05 | Cadrage, architecture, RAG et limites de l’agent | Valider les parcours nominal et dégradé avec les propriétaires du SI |
| M2 · Structurer les références | 10 | RA-DOC-01 candidate et évolution | Réemploi indépendant et décision de publication |
| M3 · Guider les choix | 03, 12 | Comparaison des options et veille | Coût réel par tâche, contraintes contractuelles et test de sortie |
| M4 · Livrer et exploiter | 06, 09, 11 | PoC reproductible, préparation et exercice d’incident | Essai de reprise, supervision et résultats observés sur le terrain |
| M5 · Maîtriser les risques | 07, 08 | Grille de revue, classification, catalogue des solutions | Politique autorisée, traçabilité des flux et contrôles observés |
| M6 · Transmettre et apprendre | 12, 14 | Bulletin et retour par segment | Réplication et mesure de récurrence par une deuxième équipe |
| Extension · Arbitrer | 13 | ADR, délégations et mandat simulé | Vérifier les pièces et conserver un historique versionné |

## Lecture AWS Well-Architected

Revue_AWS.md fournit des exemples pour les six piliers. Le [Generative AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/genops01.html) complète l’analyse de la qualité. Les [principes Agentic AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/design-principles.html) concernent également le futur assistant lui-même. Les questions d’une charge cible et celles de l’assistant doivent être séparées. Les éléments suivants sont des vérifications proposées.

| Pilier | Point d’appui | Vérification manquante |
|---|---|---|
| Excellence opérationnelle | PB-09, 11 et 14 | Démontrer la détection d’une dégradation, la réaction puis la vérification du correctif |
| Sécurité | PB-05, 07 et 08 | Tester l’isolation de deux dossiers et la révocation sur toutes les copies |
| Fiabilité | PB-02, 09 et 11 | Injecter en laboratoire une panne de source, de modèle et d’autorisation |
| Performance | PB-03 et 06 | Rejouer une charge représentative et contrôler les latences par segment |
| Optimisation des coûts | PB-03, 06 et 12 | Intégrer les reprises humaines, les appels répétés et le coût de sortie |
| Durabilité | PB-01 et 12 | Comparer les appels, volumes et traitements évités à qualité constante |

**Couverture partielle.** Il manque l’inventaire versionné des questions applicables, les justifications d’exclusion et le rapprochement avec les pièces d’une charge effective. Aucune note de conformité AWS n’est attribuée.

## Priorités avant orchestration

1. **Identité et provenance des dossiers.** L’exemple historique B1 et le protocole D01-E1 emploient des noms différents. Conserver dossier, protocole, version, segment et preuve ensemble. Tester le rejet d’une pièce venue d’un autre mandat.
2. **Décisions et droits.** La revue PB-13 compare les portées exactes et les délégations déclarées. Valider les chevauchements, les signatures et les droits effectifs hors du modèle. Une proposition de l’agent ne doit jamais publier une norme.
3. **Contrats d’entrée et de sortie.** Les commandes ont des paramètres différents. Préparer un dossier manifeste, des schémas de données versionnés et une sortie structurée commune. Vérifier la transmission des réserves de PB-08 à PB-09 puis PB-14.
4. **Essai de bout en bout.** Reprendre D01 en lecture seule et injecter une seconde mission isolée. Vérifier le refus d’un transfert entre dossiers, l’arrêt sur révocation et la conservation des preuves après reprise. Lancer l’agent uniquement après comparaison avec le parcours déterministe.

Le premier incrément recommandé est un orchestrateur local en lecture seule, avec jeu fictif, périmètre d’outils explicite et arrêt humain à chaque décision sensible.
