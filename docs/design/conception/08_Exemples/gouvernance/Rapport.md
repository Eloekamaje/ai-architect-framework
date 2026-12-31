# Registre des arbitrages · 2026-12-28

Exercice fictif · Consultation documentaire RA-DOC-01 candidate. Les identifiants SIM représentent des pièces simulées. Aucun standard bancaire réel ni déploiement approuvé.

Les pièces et mandats sont déclaratifs. Un dossier documenté reste soumis à la revue humaine.

| Décision | Option | Résultat documentaire | Fin exclue |
|---|---|---|---|
| ADR-01 | Kafka local | documentée | 2027-03-01 |
| ADR-02 | source directe | conflit avec ADR-03 | 2027-03-01 |
| ADR-03 | index contrôlé | conflit avec ADR-02 | 2027-03-01 |
| ADR-04 | cache temporaire | échéance dépassée | 2026-12-20 |
| ADR-05 | Bedrock Rerank | décision ou délégation non justifiée | 2027-03-01 |
| ADR-06 | filtre local | proposée | 2027-03-01 |

## ADR-01 · Propagation

ADR · Documents · laboratoire · synthétique · 2026-12-01

Le seuil de propagation est satisfait dans V02. Les droits sont contrôlés à la lecture. Option comparée — bus géré.

Décision — Comité de domaine / SIM-PV-1.
Risque — Retard possible lors du rejeu · Responsable métier / SIM-RISQUE-1.

- DC03 · Mise à jour conditionnelle par version. Limite — Exige des versions comparables par clé.
- DC03 · Détection des trous et reprise ordonnée. Limite — Stockage et latence de rattrapage.

Intégration — Revoir si le p99 dépasse 60 s.

## ADR-02 · Lecture principale

ADR · Documents · laboratoire · synthétique · 2026-12-01

Priorité à la fraîcheur. Option comparée — index contrôlé.

Décision — Comité de domaine / SIM-PV-2.
Risque — Version périmée ou source indisponible · Responsable métier / SIM-RISQUE-2.

- DC01 · Tolérance explicite et contrôle de fraîcheur. Limite — Mesurer depuis la source et définir un repli hors délai.
- DC01 · Lecture directe de la source autoritative avec garantie adaptée. Limite — Charge et latence accrues, vérifier la garantie de lecture.
- DC01 · Version minimale de session et repli sur la source. Limite — Transporter une version comparable jusqu’au lecteur.

Architecture — Suspendre le choix et comparer les deux voies sur le même jeu de retraits et de pannes.

## ADR-03 · Lecture principale

ADR · Documents · laboratoire · synthétique · 2026-12-01

Priorité au délai de recherche. Option comparée — source directe.

Décision — Comité de domaine / SIM-PV-3.
Risque — Version périmée ou source indisponible · Responsable métier / SIM-RISQUE-3.

- DC01 · Tolérance explicite et contrôle de fraîcheur. Limite — Mesurer depuis la source et définir un repli hors délai.
- DC01 · Lecture directe de la source autoritative avec garantie adaptée. Limite — Charge et latence accrues, vérifier la garantie de lecture.
- DC01 · Version minimale de session et repli sur la source. Limite — Transporter une version comparable jusqu’au lecteur.

Architecture — Suspendre le choix et comparer les deux voies sur le même jeu de retraits et de pannes.

## ADR-04 · Cache de session

dérogation · Documents · laboratoire · synthétique · 2026-12-01

Essai de latence limité au laboratoire. Option comparée — sans cache.

Décision — Comité de domaine / SIM-PV-4.
Risque — Retrait en cours de réponse · Responsable métier / SIM-RISQUE-4.

- DC04 · Invalider et isoler les caches puis revalider les droits. Limite — Augmente les consultations d’autorisation.

SIM-STD-04 · cache désactivé · Isoler par session et revalider chaque lecture · SIM-T4 · retrait en session testé · Désactiver le cache et purger les copies

Exploitation — Vérifier la purge et consigner la preuve de sortie.

## ADR-05 · Destination de recherche

ADR · Documents · laboratoire · synthétique · 2026-12-01

V01 propose seulement un essai. Le PV déclaré dépasse le mandat du signataire. Option comparée — reclassement local.

Décision — Équipe prototype / SIM-PV-5.
Risque — Destination à confirmer · Responsable métier / SIM-RISQUE-5.

- R06 · Liste de destinations admises par finalité et classe. Limite — Revoir chaque modification du routage.

Gouvernance — Demander une décision habilitée et vérifier la région.

## ADR-06 · Résolution de version

ADR · Documents · laboratoire · synthétique · 2026-12-01

V04 est une proposition issue de PB-12. Option comparée — tri par score.

Décision — à identifier / pièce attendue.
Risque — Ambiguïté de date · à désigner / avis attendu.

- DC01 · Tolérance explicite et contrôle de fraîcheur. Limite — Mesurer depuis la source et définir un repli hors délai.
- DC01 · Lecture directe de la source autoritative avec garantie adaptée. Limite — Charge et latence accrues, vérifier la garantie de lecture.
- DC01 · Version minimale de session et repli sur la source. Limite — Transporter une version comparable jusqu’au lecteur.

Métier — Instruire PB-07 avant une nouvelle décision.

## Arbitrage transversal

SIM-PORT-01 · Deux laboratoires documentaires fictifs · Comité des plateformes · Budget à confirmer · Revue le 20 janvier 2027

| Option | Valeur | Dépendance | Risque | Délai |
|---|---|---|---|---|
| Contrôles locaux | Autonomie | Deux équipes | Divergence des règles | 2 semaines estimées |
| Service commun | Contrôles mutualisés | Plateforme et identité | Panne commune | 6 semaines estimées |

Mesurer les jours de mise en conformité par équipe et le nombre de restitutions interdites. Arrêt dès une restitution interdite ou en l’absence de gain sur la deuxième intégration.

Proposition à instruire — Partager les tests de révocation en premier. Comparer les coûts sur deux intégrations avant toute centralisation du service. Ne pas trancher la voie de lecture tant que le conflit ADR-02 / ADR-03 persiste.
