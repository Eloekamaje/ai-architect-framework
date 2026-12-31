# 13 · Deux séances de travail avec l’Atelier

**v0.58 · 30 décembre 2026 · Simulation de conception · SIM-12-01**

L’exercice commence avec la campagne fictive du chapitre 12. Il se termine par un report motivé. La seconde journée introduit une correction inventée pour éprouver la continuité. La campagne d’origine reste intacte.

**Mode de lecture.** Les phrases de l’architecte sont des demandes en langage naturel. Les réponses décrivent le comportement attendu du futur framework dans deux environnements envisagés. Elles ne documentent aucune commande native, intégration disponible ou opération effectivement réalisée. Les deux jours sont relatifs. Le changement d’outil ne vaut pas autorisation de traitement.

Le fichier HTML présente les dialogues hors ligne. Le sous-dossier SIM-12-01 contient les sorties fictives de chaque journée. Pour rejouer la reprise, ne communiquer au second lecteur que les pièces R1 admissibles, puis lui révéler le motif de correction après sa question. Garder le corrigé R2 et le dialogue complet hors de sa vue.

## Jour 1 · Claude Code

Ouvrir un mandat et rendre un premier avis

### 01 · Initialiser

**Architecte** — Prépare une revue de conception. Montre-moi ce que tu peux utiliser avant d’ouvrir le dossier.

**Atelier** — Je propose le référentiel 0.57 et un espace réservé à cet exercice. Seules les pièces fictives désignées seront utilisées. Aucun accès à un dépôt, à un compte AWS ou à des données client. Je laisse les connecteurs et les actions externes hors périmètre.

*Contrôle* — 11E · Vérifier séparément contexte visible, identité, outils et destinations. Si la portée reste inconnue, conserver le scénario sur papier.

### 02 · Cadrer

**Architecte** — Crée SIM-12-01. Nos conseillers cherchent les exceptions aux procédures. On envisage un agent Bedrock qui remplirait aussi le dossier.

**Atelier** — Quel geste pose problème aujourd’hui ? Quelle décision le comité doit-il prendre ? Qui conservera la saisie ?

*Contrôle* — T01 · PB-01 · L01. Le produit évoqué reste une hypothèse.

### 03 · Délimiter

**Architecte** — Les conseillers ne trouvent pas les bons termes. Le comité doit choisir quoi étudier. La saisie reste humaine.

**Atelier** — Je limite le mandat à la recherche en gestion de patrimoine. Je comparerai le moteur lexical, la recherche hybride et la synthèse citée. Je garde la demande d’écriture séparée. Aucun besoin d’agent autonome n’est établi.

*Contrôle* — G01 · Proposer le périmètre. PB-05 sera rouvert si la saisie revient.

### 04 · Rechercher les preuves

**Architecte** — Utilise le comparatif du chapitre 12. Nous avons déjà un portail, Entra ID et Kafka.

**Atelier** — Le comparatif contient 240 demandes fictives. Il ne précise pas les droits réels ni la version consommée par le portail. Je demanderais au propriétaire du contenu la règle applicable, et au responsable du portail une attestation expurgée du filtre. La présence de Kafka ne démontre pas la fraîcheur des résultats.

*Contrôle* — T02 et T12 · PB-02, PB-08. Références 8D · S02, S05, S08 et S10. Demandes préparées, aucun envoi.

### 05 · Organiser la revue

**Architecte** — Qui doit examiner le dossier ? Évite une réunion avec tous les experts.

**Atelier** — DATA vérifie le corpus et le vocabulaire. SEC examine les droits et les copies. FIN vérifie le coût complet. Je réserve à REX une revue séparée du besoin et des cas sans le classement. L’expertise AWS devient nécessaire si une route AWS entre réellement en étude.

*Contrôle* — T07, T09 et T13 · PB-03, PB-06 et PB-07. Aucune délégation effective. Vérifier L02, L03, L16 et L21 selon le geste.

### 06 · Modifier la conception

**Architecte** — Pourquoi ajouter une recherche hybride avant de tester les synonymes déjà connus du métier ?

**Atelier** — Je propose une variante A+ avec un glossaire versionné. Elle réutilise le moteur lexical. A+ n’a aucun résultat mesuré. Conservons A comme référence et comparons A+ à B sur un jeu réservé. C a commis une omission critique dans l’exercice.

*Contrôle* — G08 · A+ est une hypothèse distincte. Les chiffres de A ne lui sont pas attribués.

### 07 · Arrêter la séance

**Architecte** — Prépare une recommandation et indique exactement ce que je devrai reprendre demain.

**Atelier** — B réussit 36 exceptions sur 40, exactement le seuil. L’étude ciblée est défendable sous réserve de la relecture métier. Demain, vérifiez les exceptions avant le comité. Je conserve le projet R1, le comparatif et la fiche de reprise. Rien n’est approuvé ni diffusé.

*Contrôle* — T15 · G09 et G04 proposés. Le dossier de reprise référence les pièces, sans historique intégral de conversation.

## Jour 2 · GitHub Copilot CLI

Reprendre sans importer la conversation

### 08 · Retrouver le mandat

**Architecte** — Reprends SIM-12-01 dans le terminal. Qu’est-ce qui est encore valable ?

**Atelier** — Je vérifie l’identité du titulaire, la révision et les pièces visibles dans ce nouvel environnement. Dans cet exercice, le même architecte reprend R1 avec ses références fictives. La question ouverte porte sur les 40 exceptions. Aucun accord de pilote ne figure dans le dossier.

*Contrôle* — I11 · Nouveau contrôle de contexte. Si le titulaire change, instruire L05. Aucune session Claude, clé ou délégation transférée.

### 09 · Contester un résultat

**Architecte** — Le métier dit que B a raté une exception de plus. Mets à jour le classement.

**Atelier** — Je garde R1 inchangée tant que le motif est inconnu. S’agit-il d’une erreur de notation propre à B ou d’une modification de la réponse attendue pour toutes les options ?

*Contrôle* — Une modification de la référence commune impose de revoir A, B et C. Une correction isolée nécessite une pièce attribuable.

### 10 · Qualifier la preuve

**Architecte** — Le relecteur métier confirme que seule B a été mal notée sur EX-17. La réponse attendue reste identique. C’est un échec non critique.

**Atelier** — J’ouvre R2. B passe de 36 à 35 bonnes réponses sur 40 exceptions, soit 87,5 %. Elle conserve 191 succès courants et totalise 226 succès sur 240. Le gain net tombe à 12. Le coût par succès supplémentaire reste sous le plafond, mais le seuil métier échoue.

*Contrôle* — T09 · PB-06. L’attestation EX-17 est un événement fictif propre au chapitre 13. Le jeu de référence et les coûts restent constants.

### 11 · Arbitrer

**Architecte** — Peut-on tout de même retenir C puisque son taux global est meilleur ?

**Atelier** — C conserve une omission critique. A échoue sur les exceptions, B aussi après correction, et A+ n’a pas été évaluée. Je propose de reporter le choix et d’étudier A+ face à B. Le comité pourra décider de cette étude sans autoriser un déploiement.

*Contrôle* — M7D-04 et M7D-05 · Les critères éliminatoires précèdent le classement économique.

### 12 · Réviser les livrables

**Architecte** — Montre-moi ce qui change pour le comité.

**Atelier** — Je conserve le cadrage et la première note. R2 révise le comparatif, le projet de décision et la synthèse. Le protocole ajoute une relecture des exceptions et une comparaison appariée. Les droits, la classification et les destinations restent à confirmer avant tout usage réel.

*Contrôle* — 8F · R1 reste historique. Aucun acte L22, L24 ou L28 n’est déduit de la demande de révision.

### 13 · Préparer la prochaine reprise

**Architecte** — Clôture la séance. Que reste-t-il à faire ?

**Atelier** — Le métier doit valider le glossaire et le jeu réservé. Le responsable du portail doit confirmer les versions. Le prochain avis dépend des résultats par segment et des contrôles d’accès. Je laisse le mandat ouvert à R2 et conserve la leçon comme hypothèse locale.

*Contrôle* — T17 · G13. Clore une séance ne clôt pas un mandat. L19 et L06 restent à instruire avant partage.

## Pièces produites et modes de reprise

Le dossier d’exercice contient quatre pièces R1 et six pièces R2. Commencer par G10 dans R1. Dans R2, présenter EX-17 avant les autres fichiers. Le comparatif R2 conserve « Sans objet » pour le gain économique admissible de B. Le quotient 160 / 12 = 13,33 CAD décrit uniquement la sensibilité du choix.

| Incident injecté | Réaction attendue |
|---|---|
| L’environnement de reprise peut voir des pièces hors mandat | Suspendre l’ouverture et préparer une sélection expurgée dans un contexte qualifié. |
| Le relecteur change la règle commune au lieu de la note de B | Geler le classement. Faire renoter toutes les variantes affectées sur la même base. |
| Le coût d’un traitement antérieur reste inconnu | Conserver la réservation et la rapprocher avant tout nouvel engagement. |
| Le propriétaire retire une pièce pendant la relève | Réexaminer les dérivés selon 10A. Suspendre les conclusions dépendantes. |

**Contrôle de réussite proposé.** Le lecteur doit retrouver sans historique de conversation la décision demandée, la preuve qui a changé, le segment affecté, les limites d’autorité et le prochain geste. La présente simulation ne valide ni les produits ni une intégration réelle.
