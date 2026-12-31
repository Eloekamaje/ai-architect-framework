# Revue AWS Well-Architected · guide de préparation

**Révision 7C du 30 décembre 2026.** Pour les identifiants actuels, ouvrir la matrice et le registre 7C depuis le sommaire. Les exemples antérieurs restent associés à leur édition et demandent un rapprochement par intention avant réemploi.

Voir Referentiel_AWS.md pour la procédure de mise à jour et les éditions contrôlées. Les six exemples ci-dessous sont complétés par le registre des deux Lens IA. Le guide AWS de chaque Lens indique le téléchargement et l’importation du JSON dans le WA Tool. Vérifier la version déjà disponible avant toute importation.

## 1. Définir ce que l’on examine

Nommer la charge de travail, son propriétaire, les utilisateurs, les données, la région, les dépendances, les actions autorisées et la version. Distinguer l’assistant d’architecture de la solution examinée. La présence d’un assistant dans la démarche ne rend pas la solution agentique.

- Pour une cible AWS, utiliser le [socle Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/userguide/lenses.html). Il est appliqué automatiquement à la définition d’une charge de travail dans AWS WA Tool.
- Pour la génération, ajouter la [Generative AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/generative-ai-lens.html). Consigner la version examinée et la sélection réelle dans l’outil ou la référence documentaire utilisée.
- Si le système choisit des actions ou délègue des tâches, compléter avec les [principes Agentic AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/design-principles.html). Identifier les outils permis, limites, conditions d’arrêt, approbations et traces. Évaluer le framework lui-même dans un dossier séparé.
- Maintenir les politiques internes dans un registre distinct avec leur propriétaire. Ne pas attribuer à AWS une exigence locale.

## 2. Fixer les critères avant l’essai

Préciser le résultat métier attendu et le processus de référence. Geler le jeu validé par les experts, les versions et la charge. Définir le p95 de bout en bout, le plafond de coût à devise et volume constants, la qualité minimale et les scénarios critiques. Distinguer les critères éliminatoires des préférences. Un résultat absent reste inconnu.

## 3. Examiner les six piliers dès la conception

Les six entrées ci-dessous illustrent la méthode. Pour une revue complète, reprendre toutes les questions des référentiels applicables à partir des documents autorisés ou du rapport AWS. Justifier chaque exclusion. Sans liste complète, déclarer la couverture partielle.

| Pilier et question AWS | Question de travail | Preuve recherchée |
|---|---|---|
| Excellence opérationnelle · [GENOPS01](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/genops01.html) | Comment détecter une baisse de qualité après modification ? | Comparatif versionné et procédure de réaction |
| Sécurité · [GENSEC01](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/gensec01.html) | Qui peut appeler chaque point de terminaison du modèle ? | Permissions effectives et essais autorisés et refusés |
| Fiabilité · [GENREL01](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/genrel01.html) | Les quotas couvrent-ils les pointes ? | Test de charge, débit de jetons et comportement à saturation |
| Efficacité des performances · [GENPERF01](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/genperf01.html) | Les mesures représentent-elles les tâches réelles ? | Corpus validé, résultats par segment et latences |
| Optimisation des coûts · [GENCOST01](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/gencost01.html) | Quel modèle satisfait les exigences au meilleur coût global ? | Coûts comparables incluant reprises, stockage et inférence |
| Durabilité · [GENSUS01](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/gensus01.html) | Comment adapter les ressources à l’usage ? | Capacité inutilisée, durée active et comparaison à qualité égale |

### Registre à remplir pour chaque question et pratique applicable

| Source et ID | Version examinée | État et justification | Preuve datée | Risque | Action et responsable | Échéance et test de clôture |
|---|---|---|---|---|---|---|

États locaux possibles — démontré, écart, inconnu, sans objet justifié. Éviter tout score global qui masquerait un risque critique. Pour un RAG, tester séparément les droits sur chaque document. L’accès au modèle et l’accès aux sources sont deux contrôles différents.

## 4. Rendre un avis et organiser la reprise

Présenter trois conclusions indépendantes. Les critères du PoC sont-ils atteints ? Que reste-t-il à vérifier dans la conception ? Quelle décision demande-t-on à quelle autorité ? Après changement de modèle, de droits, de sources ou d’outils, identifier les questions affectées et rejouer les tests concernés. Conserver la version précédente.

### Revue AWS · exemple fictif C1 du kit

Le PoC satisfait les seuils déclarés. La revue reste partielle. Pour GENSEC01, le résultat agrégé de zéro accès interdit réussi ne précise pas quelles identités ont été testées sur le point de terminaison. État inconnu. L’équipe plateforme devra fournir les politiques effectives et les traces de tests avant la revue du pilote. Pour GENREL01, la charge de dix utilisateurs simultanés ne démontre pas que les quotas couvrent la pointe prévue. Demander la volumétrie cible et un essai de saturation. Présenter le dossier pour instruction sans conclure à une aptitude à la production.
