# Matrice de traçabilité métier · 5M

Les six missions M1 à M6 reformulent les thèmes du poste senior. Les 17 lignes de travail constituent un découpage proposé. La ligne X01 décrit une extension distincte. Les références de playbooks, d’experts, d’exigences et de décisions servent à préparer la revue. Elles ne prouvent ni l’adéquation d’une personne au poste ni la conformité d’une réalisation.

## Sources et limites

- Les échanges des 15, 17 et 29 décembre 2026 rattachent le mandat senior au nº 36706 et distinguent le poste en chef nº 33776.
- [Annonce publique de la Banque Nationale reprise par Emplois.ca](https://www.emplois.ca/national-bank-of-canada/jobs/architecte-ai-montreal-qc-958543eb4235), publiée le 17 novembre 2026 et consultée le 29 décembre. La section « Ton emploi » recoupe les six missions dans leur ordre. L’annonce consultée ne montre pas le numéro. Le texte RH officiel numéroté reste à rapprocher avant d’affirmer une correspondance exacte.
- L’extension de portefeuille provient du cadrage antérieur de l’atelier. Elle exige un mandat propre. L’usage de PB-13 pour une décision locale ne suffit pas à conférer un mandat de portefeuille.

## Comment lire les liens

Consulter le [catalogue des playbooks et des expertises](../Matrice.md), les [critères K](../5K/Matrice_Flux_5K.md) et les [actes L](../5L/Matrice_RACI_5L.md). Les renvois sélectionnent les éléments utiles à chaque ligne. Les rôles et critères demeurent à confirmer.

## T01 · M1 · Reformuler le besoin et définir la valeur

- **Playbooks** — [PB-01](../03_Playbooks/PB-01.md)
- **Expertises possibles** — SOL IA ENT
- **Exigences** — K01 K16
- **Décisions** — L01 L16
- **Livrable** — Fiche de mandat et référence métier
- **Critère de revue** — Le commanditaire peut retenir le parcours actuel.
- **Exemple D08** — Cadrer la population et le coût de l’erreur.
- **À confirmer** — Confirmer le résultat attendu sur les exceptions.

## T02 · M1 · Décomposer le parcours et les responsabilités

- **Playbooks** — [PB-02](../03_Playbooks/PB-02.md)
- **Expertises possibles** — SOL DATA DIST
- **Exigences** — K02 K07 K09
- **Décisions** — L02 L07 L09
- **Livrable** — Schémas des flux nominal et dégradé
- **Critère de revue** — Chaque flux nomme sa source, son destinataire et le traitement de la panne.
- **Exemple D08** — Conserver Entra ID, Kafka et le registre dans les hypothèses.
- **À confirmer** — Identifier les autorités et les contrats existants.

## T03 · M1 · Examiner une recherche documentaire augmentée

- **Playbooks** — [PB-04](../03_Playbooks/PB-04.md)
- **Expertises possibles** — IA DATA SEC
- **Exigences** — K08 K11 K12
- **Décisions** — L08 L11 L12
- **Livrable** — Carte des contenus visibles et protocole de fidélité
- **Critère de revue** — Séparer droit de lecture, qualité de recherche et qualité de synthèse.
- **Exemple D08** — Comparer B et C sur les mêmes cas.
- **À confirmer** — Qualifier les titres, les extraits et les sources applicables.

## T04 · M1 · Délimiter les pouvoirs d’un agent

- **Playbooks** — [PB-05](../03_Playbooks/PB-05.md)
- **Expertises possibles** — SOL SEC RESP
- **Exigences** — K01 K02 K16
- **Décisions** — L21
- **Livrable** — Contrat d’autonomie et motifs d’arrêt
- **Critère de revue** — Chaque opération admise a une limite et une autorité.
- **Exemple D08** — La consultation ne modifie aucun dossier client.
- **À confirmer** — Justifier toute action future et son mode de confirmation.

## T05 · M2 · Dégager une référence à partir de plusieurs contextes

- **Playbooks** — [PB-10](../03_Playbooks/PB-10.md)
- **Expertises possibles** — ENT SOL DATA
- **Exigences** — K04 K18
- **Décisions** — L22 L27
- **Livrable** — Fiche de référence candidate et contre-exemple
- **Critère de revue** — Les invariants sont distingués des paramètres locaux.
- **Exemple D08** — Étudier la séparation entre recherche et contrôle des droits.
- **À confirmer** — Comparer un second contexte autorisé avant généralisation.

## T06 · M2 · Faire évoluer les normes et leurs contrôles

- **Playbooks** — [PB-10](../03_Playbooks/PB-10.md), [PB-07](../03_Playbooks/PB-07.md)
- **Expertises possibles** — ENT SEC REX
- **Exigences** — K03 K04 K18
- **Décisions** — L03 L22 L27
- **Livrable** — Proposition de révision et analyse d’impact
- **Critère de revue** — Une équipe peut déterminer si la règle s’applique et comment la contester.
- **Exemple D08** — Proposer un contrôle de retrait en session.
- **À confirmer** — Confirmer le détenteur de la norme et son circuit de publication.

## T07 · M3 · Comparer fournisseurs, services et modèles

- **Playbooks** — [PB-03](../03_Playbooks/PB-03.md)
- **Expertises possibles** — AWS IA FIN
- **Exigences** — K10 K17 K18
- **Décisions** — L10 L17 L18
- **Livrable** — Décision d’architecture ou plan de comparaison
- **Critère de revue** — Les coûts et performances sont comparables sur des routes admises.
- **Exemple D08** — Garder la synthèse conditionnelle à la preuve de résidence.
- **À confirmer** — Confirmer les options AWS, Claude ou OpenAI réellement recevables.

## T08 · M3 · Examiner dépendance et réversibilité

- **Playbooks** — [PB-03](../03_Playbooks/PB-03.md), [PB-02](../03_Playbooks/PB-02.md)
- **Expertises possibles** — ENT DIST OPS
- **Exigences** — K05 K14 K20
- **Décisions** — L05 L14 L20
- **Livrable** — Plan de sortie et parcours réduit
- **Critère de revue** — La reprise préserve les contrôles et les droits.
- **Exemple D08** — Distinguer recherche sans synthèse et atelier sans harnais.
- **À confirmer** — Convenir du délai de reprise et valider l’indépendance des chemins.

## T09 · M4 · Préparer une expérimentation comparative

- **Playbooks** — [PB-06](../03_Playbooks/PB-06.md)
- **Expertises possibles** — IA RESP FIN
- **Exigences** — K11 K12 K13
- **Décisions** — L11 L12 L13
- **Livrable** — Protocole et grille de résultats par segment
- **Critère de revue** — Les critères précèdent les résultats et incluent un témoin.
- **Exemple D08** — Comparer A et B sur documents fictifs.
- **À confirmer** — Faire approuver le corpus et les seuils avant essai.

## T10 · M4 · Relier architecture, code et intégrations

- **Playbooks** — [PB-07](../03_Playbooks/PB-07.md), [PB-09](../03_Playbooks/PB-09.md)
- **Expertises possibles** — SOL SEC OPS
- **Exigences** — K04 K08 K15 K18
- **Décisions** — L04 L08 L15 L18
- **Livrable** — Fiche de revue de réalisation
- **Critère de revue** — Chaque écart relie un flux à la version examinée et à une preuve.
- **Exemple D08** — Décrire la vérification des titres avant exposition.
- **À confirmer** — Obtenir ultérieurement les pièces réelles et un relecteur habilité.

## T11 · M4 · Préparer l’ouverture et le retour au service

- **Playbooks** — [PB-09](../03_Playbooks/PB-09.md), [PB-11](../03_Playbooks/PB-11.md)
- **Expertises possibles** — OPS SEC DIST
- **Exigences** — K08 K09 K14 K15
- **Décisions** — L25 L26 L28
- **Livrable** — Avis de préparation et conditions de reprise
- **Critère de revue** — Les décisions d’ouverture et de reprise ont des preuves distinctes.
- **Exemple D08** — Ajourner le pilote réel, isoler les dépendances communes.
- **À confirmer** — Identifier le responsable de service et le mode réduit autorisé.

## T12 · M5 · Protéger les données à chaque changement de finalité

- **Playbooks** — [PB-08](../03_Playbooks/PB-08.md)
- **Expertises possibles** — DATA SEC
- **Exigences** — K02 K07 K10 K19
- **Décisions** — L02 L07 L10 L19
- **Livrable** — Matrice de classification et de destinations
- **Critère de revue** — Aucun droit de transfert n’est déduit d’un droit de lecture.
- **Exemple D08** — Qualifier B3, B4, B6 et le résultat expurgé C1.
- **À confirmer** — Obtenir la grille officielle et les autorités de chaque usage.

## T13 · M5 · Revoir les risques et instruire les écarts

- **Playbooks** — [PB-07](../03_Playbooks/PB-07.md), [PB-08](../03_Playbooks/PB-08.md)
- **Expertises possibles** — SEC RESP REX
- **Exigences** — K03 K04 K08 K10
- **Décisions** — L03 L22 L23 L24
- **Livrable** — Registre des écarts et avis minoritaires
- **Critère de revue** — Distinguer preuve manquante, dérogation et risque restant.
- **Exemple D08** — La route inconnue reste à instruire.
- **À confirmer** — Vérifier les délégations, les exceptions permises et leur échéance.

## T14 · M5 · Rendre le service mesurable et soutenable

- **Playbooks** — [PB-08](../03_Playbooks/PB-08.md), [PB-09](../03_Playbooks/PB-09.md)
- **Expertises possibles** — OPS AWS FIN
- **Exigences** — K13 K14 K15 K17
- **Décisions** — L13 L14 L15 L17
- **Livrable** — Objectifs de service et coût par résolution utile
- **Critère de revue** — Échecs, reprises et traces sont inclus dans le périmètre.
- **Exemple D08** — Examiner une panne du registre puis une panne de synthèse.
- **À confirmer** — Faire arbitrer les seuils de disponibilité et les enveloppes.

## T15 · M6 · Expliquer les effets et limites de l’IA

- **Playbooks** — [PB-07](../03_Playbooks/PB-07.md), [PB-14](../03_Playbooks/PB-14.md)
- **Expertises possibles** — RESP IA REX
- **Exigences** — K04 K11 K12
- **Décisions** — L04 L11 L12
- **Livrable** — Note métier et cas de recours humain
- **Critère de revue** — Le destinataire sait expliquer une limite et son recours.
- **Exemple D08** — Illustrer le risque d’une citation fidèle mais périmée.
- **À confirmer** — Faire reformuler la décision par un conseiller représentatif.

## T16 · M6 · Transformer la veille en décision de réexamen

- **Playbooks** — [PB-12](../03_Playbooks/PB-12.md)
- **Expertises possibles** — AWS ENT IA
- **Exigences** — K01 K18
- **Décisions** — L01 L18 L27
- **Livrable** — Note de changement et mandats touchés
- **Critère de revue** — Une évolution externe ouvre une analyse avec propriétaire et échéance.
- **Exemple D08** — Repérer les décisions dépendantes d’un modèle retiré.
- **À confirmer** — Désigner la personne qui maintient les références.

## T17 · M6 · Capitaliser et transmettre une leçon

- **Playbooks** — [PB-14](../03_Playbooks/PB-14.md)
- **Expertises possibles** — DATA RESP OPS
- **Exigences** — K06 K19
- **Décisions** — L06 L19
- **Publication conditionnelle** — Seulement si la leçon conduit à une révision du framework, ouvrir une décision distincte L27 avec K03, K04, K05, K18 et K20. Le responsable de la méthode examine les avis, les visas, les impacts et les conditions de retrait.
- **Livrable** — Leçon candidate et protocole expurgé
- **Critère de revue** — Le résultat reste lié à sa période et à son autorisation.
- **Exemple D08** — Reprendre la question TR-01 sans importer le visa de D03.
- **À confirmer** — Confirmer l’admission du test par la cible et la fin du partage.

## X01 · EXT · Arbitrer une orientation de portefeuille

- **Playbooks** — [PB-13](../03_Playbooks/PB-13.md)
- **Expertises possibles** — ENT FIN REX
- **Exigences** — K01 K04 K16
- **Décisions** — L01 L22 L24
- **Livrable** — Options de trajectoire et dossier d’investissement
- **Critère de revue** — Le mandat de portefeuille et son décideur sont établis séparément.
- **Exemple D08** — Aucune généralisation bancaire à partir de D08.
- **À confirmer** — Obtenir un mandat distinct et les données de portefeuille.

