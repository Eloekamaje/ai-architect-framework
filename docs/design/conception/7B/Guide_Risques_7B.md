# 7B · Du risque à la décision d’architecture

**Atelier Architecte IA · 0.42 · Conception proposée · 29 décembre 2026**

## 1. Partir du dommage métier

Un conseiller perd le droit de consulter une procédure. Kafka a quatre minutes de retard. Le danger immédiat est qu’un titre ou un passage soit encore affiché. La lenteur de la synchronisation est un indice à examiner. Seules les preuves de restitution permettent de qualifier l’exposition.

**Décision à préparer.** Peut-on conserver la recherche, dans quelles conditions et qui pourra autoriser sa reprise ? Il faut distinguer le droit courant, la fraîcheur des copies et la disponibilité pour les lecteurs encore habilités. Chacune de ces questions demande sa propre preuve.

### Utiliser les deux tables

1. Dans **Risques_par_architecture_7B.csv**, retenir les options 7A réellement présentes. Pour chacune, commencer par la question de départ et les deux ou trois risques proposés. Ces suggestions ne classent pas la gravité.
2. Dans **Catalogue_Risques_7B.csv**, filtrer les identifiants utiles. Vérifier aussi les autres candidats à partir des flux concrets. Une nouvelle frontière de confiance, un cache commun, une nouvelle finalité ou une route de secours impose de réexaminer les dépendances. Ajouter tout risque absent du catalogue.
3. Ouvrir une fiche par combinaison pertinente de mandat, variante, version, opération et dommage. Relier les fiches qui partagent une cause ou un contrôle. Une même panne peut avoir plusieurs conséquences. Ne pas compter deux fois la même perte.
4. Préparer l’avis avec PB-08 puis PB-07. En cas d’incident présumé, passer d’abord par PB-11 et le responsable d’incident L25. Les mesures de confinement et de reprise sont des propositions à soumettre aux personnes habilitées.

**Périmètre.** Les 36 entrées comprennent 11 risques de sécurité et de délégation, 5 de cohérence distribuée, 5 d’évaluation, 3 de données, 3 liés aux agents, 3 de résilience, 2 économiques, 2 de recherche et 2 de génération. Les 273 associations aux 18 options servent à rechercher des candidats. Elles ne représentent ni 273 incidents ni une preuve de conformité.

## 2. Qualifier sans masquer un blocage

| Question | Renseignement attendu | Effet sur l’avis |
|---|---|---|
| Quel dommage ? | Personnes concernées, opération, information exposée, durée, réversibilité et portée commune | Isoler les effets graves même si leur fréquence est faible. |
| Dans quelles circonstances ? | Préconditions, fréquence d’exposition, cas déjà observés, incertitudes et sources | Une fréquence inconnue demeure inconnue. Documenter l’hypothèse et le besoin de mesure. |
| Quel contrôle existe réellement ? | Version, propriétaire, flux protégés, dépendances et preuve datée | Distinguer un contrôle proposé, déclaré, vérifié et défaillant. |
| Que reste-t-il après traitement ? | Scénario résiduel, gravité, probabilité selon la grille de l’entreprise et limites des preuves | Éviter, réduire, transférer contractuellement si applicable ou demander un arbitrage d’acceptation. |
| Qui peut statuer ? | Délégation, périmètre, échéance et condition de retrait | L’autorité L24 instruit l’acceptation du risque résiduel. Une exception à une règle exige séparément L23 si elle est recevable. |

**Trois niveaux de décision proposés.** Une opération interdite ou un critère éliminatoire échoué bloque l’usage concerné. Une preuve décisive absente laisse la conclusion en réserve. Un contrôle démontré autorise la présentation de l’avis dans la portée testée. Le pilote et la production gardent leurs propres actes. Aucune moyenne pondérée ne lève un blocage.

Les codes K et L orientent vers les exigences 5K et les décisions 5L. Ils ne donnent aucun pouvoir d’action. L22 concerne l’architecture, L21 l’investigation et L26 la reprise d’un service. Aucun de ces actes ne suffit à autoriser une écriture métier. Le pilote du traitement propose les mesures. L’autorité compétente doit être confirmée pour chaque entreprise.

## 3. Cas approfondi · Retrait de droit avec Kafka en retard

**Contexte fictif E05.** Un retrait prend effet à 10 h. Une requête apparaît à 10 h 01. La projection converge à 10 h 04. Une trace ultérieure confirme la restitution du titre à une personne révoquée. L’utilisateur témoin encore habilité échoue ensuite. Aucun déploiement ni test réel n’est décrit ici.

| Point de décision | Risque et antipattern | Traitement proposé | Preuve avant reprise |
|---|---|---|---|
| Connexion | R01 · utiliser la connexion Entra ID comme autorisation documentaire | Identifier l’appelant et vérifier la ressource, l’opération et la portée au service responsable. | Deux identités, même ressource, décisions conformes aux droits attendus. |
| Publication | DC02 · enregistrer le retrait et publier séparément sans rapprochement | Si la source est maîtrisée, associer changement et événement à publier dans une transaction locale. Sinon, étudier la capture de changements et la réconciliation. | Interruption après validation, notification récupérée et versions rapprochées. |
| Projection | DC01, DC03 et R03 · appliquer les messages dans leur ordre d’arrivée | Distinguer état complet et différence incrémentale. Conserver la version de retrait et détecter les trous. | Après la version 5, livrer 7, 7 puis 6. Pour un état complet 7 validé, éviter toute régression. Pour des différences, rétablir la séquence ou reconstruire avant utilisation. |
| Recherche et cache | R02 et DC04 · afficher le titre depuis un résultat déjà mémorisé | Contrôler les droits avant toute exposition. Vérifier aussi extraits, contexte envoyé au modèle et restitution. Isoler les consommateurs communs. | Cache chaud, session existante et retrait entre recherche et réponse. Vérifier l’absence de tout contenu protégé après le retrait selon la règle applicable. |
| Restauration | DC05 · rouvrir sur un ancien index | Isoler la restauration, rapprocher les retraits et contrôler les copies. | Restaurer en simulation une version antérieure au retrait et vérifier que le document retiré reste inaccessible. |
| Reprise | OP03 · conclure au succès parce que tout est refusé | Tester avec un témoin encore habilité. Distinguer service indisponible et décision d’accès correcte. | Refus du lecteur révoqué et succès du témoin pour le même périmètre, avec preuve de surveillance. |

**Avis à l’issue du cas.** L’exposition du titre est établie dans le scénario. Le lien causal avec Kafka reste à démontrer. Le témoin autorisé échoue, donc la reprise générale demeure en réserve. Une reprise partielle nécessite une isolation prouvée, des tests sur chaque chemin maintenu et une décision L26. Si le registre des droits est indisponible, suspendre la lecture protégée plutôt que de faire confiance à une copie sans garantie applicable.

**Mesures distinctes.** Mesurer le délai entre retrait effectif et refus observé, le délai de convergence, le délai de purge, les expositions confirmées après retrait et les succès légitimes. Préciser la précision des horloges et les intervalles d’observation. Le premier refus constaté ne garantit pas que tous les chemins ont refusé depuis le retrait. La fenêtre de quatre minutes décrit ici la projection seule.

## 4. Cinq autres dossiers à challenger

| Cas fictif | Chaîne de risques | Décision et épreuve discriminante |
|---|---|---|
| E01 · Synthèse documentaire | RG01 → RG02 → GE01, avec R06 et R04 | Tester la récupération sur demandes de référence puis figer les passages. Retirer la preuve décisive et exiger une abstention. Vérifier les traces et replis communs avant tout usage réel. |
| E02 · Formulaires | EV01 et DC01 | Le taux de détection de 99,5 % masque un cas critique manqué. Suspendre l’ouverture et confronter la version de règle au lot critique élargi. |
| E03 · Transaction incertaine | R09 → R10 → AG03 | Le redémarrage doit préserver le statut incertain de OP-17. Obtenir une preuve du destinataire avant tout renvoi. Si l’effet existe, clôturer sans répéter l’action. |
| E04 · Migration de modèle | CO01, EV05, OP01 et OP02 | Le gain unitaire de 18,18 % ne compense ni 83 % sur les exceptions pour 90 % exigés, ni le déficit de 8 000 jetons par minute. Conserver la référence admise et instruire la restauration. |
| E06 · Standardisation | AG02 et DC01 | Faire contester la portée de la référence par une personne indépendante. Deux solutions de lecture ne justifient aucune obligation générale de Kafka ni une autorisation d’écriture. |

## 5. Fiche de risque à joindre au dossier

| Champ | Exemple de rédaction pour E05 |
|---|---|
| Identifiant et périmètre | E05 · R02 · recherche de titres · version à établir · exercice fictif |
| Événement et dommage | Titre confidentiel visible après retrait. Étendue des autres consultations à déterminer. |
| Causes candidates | Projection en retard, cache partagé ou contrôle trop tardif. Aucune cause racine confirmée. |
| Preuve et limite | Trace corrélée du scénario. Exiger la source, la version, la date, le lecteur habilité et les règles de conservation avant toute transposition. |
| État avant traitement | Usage bloqué. Fréquence inconnue. Appliquer la grille métier lorsque le périmètre sera confirmé. |
| Mesures et responsable | Prévention par contrôle du droit courant, détection par rapprochement minimal des décisions et confinement sous L25. Responsable des droits à confirmer. |
| Test et observation | Refus du lecteur révoqué, échec du témoin habilité. Contrôle de reprise insuffisant. |
| Risque résiduel | Retrait possible entre vérification et exposition. Étudier une frontière de contrôle commune et faire préciser l’instant métier opposable. |
| Suite et échéance | Avant toute réouverture, obtenir le résultat des deux témoins et la décision L26. Réexaminer au changement de cache, d’index, de politique ou de route. |

**Indépendance des preuves.** Un test prévu reste à réaliser. Une réserve levée sur une version ne se transfère pas à la version suivante sans analyse d’impact. Conserver les conclusions contradictoires et tout résultat négatif. Si la pièce ne peut être communiquée, demander une attestation autorisée précisant sa portée et ses limites.

## 6. Origine et limites

Les codes R01 à R11 et DC01 à DC05 reprennent les catalogues internes de sécurité et de distribution. Les traitements résiduels associés proviennent de catalogue/solutions.csv. EV01 et CO01 développent deux fiches de delegation/risques.csv. Les 18 autres scénarios sont des propositions 7B. Les contrôles communs du framework, notamment la confidentialité du mandat et l’indépendance d’une revue, s’examinent même si l’option cible ne les mentionne pas.

Références de conception consultées le 29 décembre 2026, à requalifier lors de la revue des standards.

- [AWS Prescriptive Guidance · Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) pour la double écriture et le traitement des doublons.
- [AWS Well-Architected · Agentic AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/design-principles.html) pour la portée, les limites et la traçabilité des agents.
- [NIST AI 600-1 · Generative Artificial Intelligence Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) pour le cadrage des risques de l’IA générative.

Ces références orientent la méthode. La taxonomie, les associations et les décisions illustrées sont propres à l’atelier. Les obligations locales, les seuils et les délégations restent à confirmer. La couverture exhaustive des Lens AWS relève de 7C. La contre-revue indépendante de 6E reste ouverte.
