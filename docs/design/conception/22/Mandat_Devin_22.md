# Mandat Devin · 22F · première étude en lecture seule

Joindre Atelier_Conception_v0.67.zip. Ce document remplace la première consigne des chapitres 20 et 21 pour la prochaine séance. Ces chapitres restent utiles pour les contrats et les futures livraisons.

## Consigne à transmettre

Tu étudies le produit Atelier Architecte IA, destiné à aider un architecte à produire et reprendre une recommandation vérifiable. Remets une étude sur pièces. Ne modifie aucun dépôt, n’installe aucun framework, n’active aucun modèle supplémentaire, connecteur ou compte cloud. N’utilise que la documentation et les pièces synthétiques autorisées. Signale ce qui n’est pas accessible.

Lis d’abord le chapitre 22 et la matrice 22E. Vérifie les capacités S01 à S12 au chapitre 15, les contrats et les restrictions 16, les réserves 17, les cas de reprise 20 et le découpage 21. Ne considère ni les traces de laboratoire ni le G09 reconstitué comme un accord métier.

**Question de décision.** Quel est le plus petit produit distribuable permettant à deux architectes de reprendre une recommandation sans partager leur historique de conversation ? Examine les trois options selon les mêmes critères.

- A. Compétences Agent Skills et dossier portable, sans moteur ajouté.
- B. Parcours restreint par configuration AI-DLC, avec les mêmes compétences et pièces.
- C. Module BMAD si son installation, son retrait ou sa mise à jour justifient la dépendance.

**Remise attendue en une réponse**

1. Formuler une recommandation en une page, avec un argument contraire et le fait qui inverserait le choix.
2. Décrire les fichiers et responsabilités des quatre ensembles séparés, méthode, contenu fournisseur, profil entreprise et dossier de mandat. Indiquer ce qui dépend de Claude Code ou de Copilot CLI et comment retirer l’adaptateur.
3. Pour chaque option, classer chaque capacité comme native, configurable, à développer ou inconnue. Citer le chemin et la version vérifiables. Si les dépôts sont inaccessibles, qualifier les constats de documentaires. Ne pas déduire d’une mention de compatibilité un résultat de test sur les deux assistants.
4. Dérouler SIM-12-01 avec G09 manquant, puis les deux branches de correction indépendantes. Dérouler MC-01 avec diffusion non autorisée. Pour chaque étape, indiquer acteur, pièce, décision, arrêt et preuve à collecter. Séparer consigne au modèle et barrière technique.
5. Identifier les risques de double orchestration, perte de contexte, permission implicite et mise à jour de dépendance. Donner le périmètre et le coût relatif d’une première expérience réversible.
6. Proposer une expérience à approuver, avec cas négatifs, contrôle indépendant, seuils et procédure de retrait. Distinguer les résultats attendus des mesures réelles. Ne modifier aucun verdict 16F.

**Fin de tâche.** S’arrêter à l’étude et à la proposition. Aucune implémentation n’est autorisée ici. Ne choisir ni langage ni moteur par analogie avec les outils utilisés pour développer le produit.
