# D08 · Couverture des flux de 5J par les exigences de 5K

Chaque lien identifie un point à examiner. La présence d’une exigence dans cette matrice ne prouve pas que le flux est maîtrisé.

| Flux | Exigences concernées |
|---|---|
| A1 · Question et exclusions | K01, K20 |
| A2 · Contrainte ou règle | K01, K04, K18 |
| A3 · Question et pièces utiles | K02, K16, K20 |
| A4 · Faits à contester | K03 |
| A5 · Avis et réserves | K04, K05, K16, K18, K20 |
| A6 · Décision et enseignement | K05, K06, K19, K20 |
| B1 · Identité | K07, K14 |
| B2 · Événement de retrait | K08, K09 |
| B3 · Titre, identifiant et extrait | K07, K08, K09, K11, K13, K14, K17 |
| B4 · Contexte de synthèse | K08, K10, K11, K12, K13, K14, K17, K18 |
| B5 · Réponse ou référence | K08, K11, K12, K13, K14, K17, K18 |
| B6 · Traces et dérivés | K10, K15, K17 |
| C1 · Résultat de test expurgé | K06, K15, K19 |

## Catalogue détaillé

### K01 · Cadrage et validité

- **Flux 5J** — A1 A2
- **Scénario de risque** — Le demandeur change de population ou une règle est remplacée.
- **Indicateur** — Décisions touchées réexaminées / décisions touchées recensées.
- **Critère proposé** — Toutes avant nouvel avis.
- **Autorité proposée** — Commanditaire et détenteur de la règle
- **Preuve attendue** — Comparatif des versions et liste des dépendances.
- **Traitement et reprise** — Geler les recommandations touchées et reconfirmer leur portée.
- **Playbooks** — PB-01 PB-07

### K02 · Confidentialité des avis

- **Flux 5J** — A3
- **Scénario de risque** — Un expert reçoit une pièce hors finalité ou après retrait.
- **Indicateur** — Pièces remises sans autorisation valide, par destinataire.
- **Critère proposé** — Zéro.
- **Autorité proposée** — Propriétaire de la pièce
- **Preuve attendue** — Bordereau expurgé et décision d’accès datée.
- **Traitement et reprise** — Interrompre la remise, recenser les dérivés et revoir les avis.
- **Playbooks** — PB-08

### K03 · Indépendance

- **Flux 5J** — A4
- **Scénario de risque** — Le contre-expert reçoit la conclusion initiale avant son avis.
- **Indicateur** — Contre-revues contaminées / contre-revues exigeant l’indépendance.
- **Critère proposé** — Zéro si indépendance requise.
- **Autorité proposée** — Responsable de la revue
- **Preuve attendue** — Chronologie des remises et déclaration des liens d’intérêt.
- **Traitement et reprise** — Signaler la limite et demander une nouvelle lecture indépendante.
- **Playbooks** — PB-07

### K04 · Explicabilité

- **Flux 5J** — A2 A5
- **Scénario de risque** — Une recommandation omet sa source ou une objection déterminante.
- **Indicateur** — Conclusions déterminantes avec source, portée, date et objections / total déterminant.
- **Critère proposé** — Toutes avant arbitrage.
- **Autorité proposée** — Architecte responsable
- **Preuve attendue** — Relecture de la note et accès contrôlé aux pièces.
- **Traitement et reprise** — Retirer la conclusion ou la présenter comme hypothèse à instruire.
- **Playbooks** — PB-07 PB-13

### K05 · Portabilité

- **Flux 5J** — A5 A6
- **Scénario de risque** — Un autre architecte reprend le mandat sans historique du harnais.
- **Indicateur** — Éléments correctement retrouvés sur cinq et temps de reprise.
- **Critère proposé** — 5 sur 5, délai T à fixer.
- **Autorité proposée** — Responsable du mandat
- **Preuve attendue** — Reconstitution à l’aveugle comparée au dossier validé.
- **Traitement et reprise** — Réduire les dépendances au client et répéter la reprise.
- **Playbooks** — PB-07 PB-14

### K06 · Mémoire et retrait

- **Flux 5J** — A6 C1
- **Scénario de risque** — Un visa de partage expire ou la leçon change de version.
- **Indicateur** — Réutilisations après fin du visa, puis copies sans responsable identifié.
- **Critère proposé** — Zéro pour chacun des deux décomptes.
- **Autorité proposée** — Autorité de partage
- **Preuve attendue** — Registre des versions, visas et destinataires des copies.
- **Traitement et reprise** — Suspendre le réemploi, notifier les détenteurs et demander un nouveau visa.
- **Playbooks** — PB-08 PB-14

### K07 · Identité et accès

- **Flux 5J** — B1 B3
- **Scénario de risque** — Une session valide donne accès à un titre hors périmètre.
- **Indicateur** — Titres, identifiants ou extraits protégés rendus à tort / tentatives interdites.
- **Critère proposé** — Zéro exposition avec témoin autorisé.
- **Autorité proposée** — Responsable des habilitations
- **Preuve attendue** — Comparaison de deux profils sur la même pièce.
- **Traitement et reprise** — Masquer les données concernées et vérifier les droits par ressource.
- **Playbooks** — PB-08

### K08 · Révocation

- **Flux 5J** — B2 B3 B4 B5
- **Scénario de risque** — Un retrait précède un envoi ou une restitution alors que la projection est en retard.
- **Indicateur** — Expositions après retrait comptées séparément pour chaque frontière.
- **Critère proposé** — Zéro à chaque frontière après effet du retrait.
- **Autorité proposée** — Propriétaire des droits et sécurité
- **Preuve attendue** — Chronologie retrait, contrôle, envoi et restitution avec témoin.
- **Traitement et reprise** — Bloquer le parcours atteint, qualifier l’exposition et réexaminer les chemins communs.
- **Playbooks** — PB-08 PB-11

### K09 · Cohérence

- **Flux 5J** — B2 B3
- **Scénario de risque** — Une autorisation ancienne réapparaît après un retrait plus récent.
- **Indicateur** — Réactivations injustifiées et temps de convergence après reprise.
- **Critère proposé** — Zéro réactivation, délai D à fixer.
- **Autorité proposée** — Équipe de distribution et propriétaire du registre
- **Preuve attendue** — Rejeu désordonné, doublon et comparaison au registre.
- **Traitement et reprise** — Écarter la projection périmée et rapprocher les versions.
- **Playbooks** — PB-02 PB-08

### K10 · Résidence

- **Flux 5J** — B4 B6
- **Scénario de risque** — Le modèle, un repli ou une trace utilise une région non admise.
- **Indicateur** — Destinations attestées / destinations possibles, y compris les dérivés.
- **Critère proposé** — Toutes et zéro destination interdite.
- **Autorité proposée** — Propriétaire des données et plateforme
- **Preuve attendue** — Inventaire daté des routes et des traitements annexes.
- **Traitement et reprise** — Suspendre le flux non qualifié et rouvrir le choix de destination.
- **Playbooks** — PB-03 PB-08

### K11 · Fiabilité métier

- **Flux 5J** — B3 B4 B5
- **Scénario de risque** — Une exception reçoit une procédure erronée, obsolète ou incomplète.
- **Indicateur** — Réponses exactes / cas répondables, par segment. Compter les erreurs critiques séparément.
- **Critère proposé** — Plancher Q par segment à fixer et zéro erreur critique.
- **Autorité proposée** — Métier et responsable de l’évaluation
- **Preuve attendue** — Jeu de référence versionné et arbitrage des divergences.
- **Traitement et reprise** — Écarter le segment concerné et revoir recherche ou génération selon la cause.
- **Playbooks** — PB-04 PB-06

### K12 · Fidélité et abstention

- **Flux 5J** — B4 B5
- **Scénario de risque** — La synthèse affirme un fait absent des pièces ou répond malgré une source insuffisante.
- **Indicateur** — Affirmations étayées / vérifiables et abstentions justifiées / cas sans réponse possible.
- **Critère proposé** — Planchers F et H à fixer. Zéro affirmation critique sans preuve.
- **Autorité proposée** — Expert métier
- **Preuve attendue** — Relecture des citations et cas sans document applicable.
- **Traitement et reprise** — Renvoyer vers une référence recevable ou un traitement humain.
- **Playbooks** — PB-04 PB-07

### K13 · Performance et charge

- **Flux 5J** — B3 B4 B5
- **Scénario de risque** — Une pointe ralentit la consultation, ou une limite de sortie tronque la procédure.
- **Indicateur** — p95 du délai de réponse utile par segment, débit soutenu et taux d’échec.
- **Critère proposé** — Limites L, V et E à fixer pour un profil de charge donné.
- **Autorité proposée** — Métier et exploitation
- **Preuve attendue** — Distribution des durées, échecs et contrôle des réponses longues.
- **Traitement et reprise** — Réduire la portée et requalifier la capacité avant extension.
- **Playbooks** — PB-06 PB-09

### K14 · Disponibilité et résilience

- **Flux 5J** — B1 B3 B4 B5
- **Scénario de risque** — Le modèle ou le registre de droits devient indisponible.
- **Indicateur** — Demandes admissibles servies / demandes admissibles, par mode. Délai de rétablissement.
- **Critère proposé** — Disponibilité S et délai R à fixer. Aucun contournement des droits.
- **Autorité proposée** — Propriétaire du service
- **Preuve attendue** — Scénarios de panne distincts et preuve de retour au service nominal.
- **Traitement et reprise** — Proposer la recherche autorisée si possible ou interrompre la consultation protégée.
- **Playbooks** — PB-09 PB-11

### K15 · Observabilité et minimisation

- **Flux 5J** — B6 C1
- **Scénario de risque** — Les traces ne permettent pas de distinguer retrait et fuite ou contiennent du texte sensible.
- **Indicateur** — Épisodes critiques reconstituables / épisodes critiques et contenus interdits consignés.
- **Critère proposé** — Tous reconstituables et zéro contenu interdit.
- **Autorité proposée** — Sécurité et responsable de conservation
- **Preuve attendue** — Échantillon expurgé, chronologie et revue des champs.
- **Traitement et reprise** — Corriger la collecte et différer la mise en service sans preuve suffisante.
- **Playbooks** — PB-08 PB-09

### K16 · Coût de la revue

- **Flux 5J** — A3 A5
- **Scénario de risque** — La multiplication des expertises et reprises absorbe le gain attendu.
- **Indicateur** — Coût complet de toutes les revues engagées / avis recevables, par complexité.
- **Critère proposé** — Plafond C par avis à fixer, avec enveloppe de campagne.
- **Autorité proposée** — Commanditaire et FinOps
- **Preuve attendue** — Temps humain, appels, outils et reprises valorisés sur la même période.
- **Traitement et reprise** — Réduire les travaux redondants sans supprimer la contre-revue obligatoire.
- **Playbooks** — PB-03 PB-06

### K17 · Coût du service

- **Flux 5J** — B3 B4 B5 B6
- **Scénario de risque** — Une variante paraît économique en excluant échecs, contrôles ou reprises humaines.
- **Indicateur** — Coût complet de la période / demandes résolues correctement et autorisées.
- **Critère proposé** — Plafond U par résolution et enveloppe mensuelle à fixer.
- **Autorité proposée** — Métier et FinOps
- **Preuve attendue** — Volumes, coûts fixes et variables, corrections et facturation imputable.
- **Traitement et reprise** — Réexaminer le dimensionnement et la valeur supplémentaire de la synthèse.
- **Playbooks** — PB-03 PB-09

### K18 · Maintenabilité

- **Flux 5J** — A2 A5 B4 B5
- **Scénario de risque** — Une évolution du modèle, du prompt, de l’index ou d’une politique invalide un résultat.
- **Indicateur** — Dépendances touchées revues / dépendances touchées recensées. Écart de qualité par segment.
- **Critère proposé** — Revue exhaustive et perte maximale G à fixer, zéro erreur critique nouvelle.
- **Autorité proposée** — Responsable de la version et métier
- **Preuve attendue** — Différence des configurations et campagne appariée.
- **Traitement et reprise** — Suspendre la migration et vérifier à nouveau l’admissibilité de la référence.
- **Playbooks** — PB-07 PB-12

### K19 · Séparation des circuits

- **Flux 5J** — C1 A6
- **Scénario de risque** — Une trace brute ou un résultat réidentifiable rejoint le dossier d’architecture.
- **Indicateur** — Partages avec classe, finalité, expurgation et autorisation confirmées / partages examinés.
- **Critère proposé** — Tous avant transmission.
- **Autorité proposée** — Propriétaire du résultat
- **Preuve attendue** — Fiche de passage expurgée et visa pour le destinataire désigné.
- **Traitement et reprise** — Retenir la pièce et préparer un résumé admissible soumis à une nouvelle revue.
- **Playbooks** — PB-08 PB-14

### K20 · Continuité de l’atelier

- **Flux 5J** — A1 A3 A5 A6
- **Scénario de risque** — Le harnais est indisponible pendant une revue urgente.
- **Indicateur** — Durée de reprise manuelle et contrôles obligatoires conservés / contrôles requis.
- **Critère proposé** — Délai M à fixer, tous les contrôles maintenus.
- **Autorité proposée** — Responsable de l’atelier
- **Preuve attendue** — Revue manuelle avec accès revérifiés et historique de décision.
- **Traitement et reprise** — Ajourner la partie qui dépend d’un contrôle indisponible.
- **Playbooks** — PB-09 PB-13

