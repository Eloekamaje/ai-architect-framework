# 7C · Conduire une revue AWS sur preuves

**Atelier Architecte IA · 0.43 · 30 décembre 2026 · Conception**

## Décision d’architecture

Pour une solution hybride, examiner d’abord les capacités que l’entreprise fournit déjà. Délimiter la charge AWS, ses dépendances locales, ses utilisateurs et ses chemins de secours. Étudier ensuite les capacités génératives et agentiques selon le comportement de chaque variante. Une revue séparée de l’assistant d’architecture évite de confondre les permissions du poste de travail et celles de la solution proposée.

## Inventaire documentaire

| Référence | Date de l’édition consultée | Groupes | Pratiques repérées |
|---|---|---:|---:|
| Cloud Foundations | 16 novembre 2026 | 7 | 45 |
| Cloud Workloads | 16 novembre 2026 | 50 | 216 |
| Generative AI Lens | 19 novembre 2025 | 29 | 51 |
| Agentic AI Lens | 10 juin 2026 | 40 | 146 |
| Total | | 126 | 458 |

La mise à jour de novembre distingue les décisions communes à l’organisation des responsabilités de la charge. Les 50 groupes de la charge couvrent les six piliers. On compte 7 groupes pour l’exploitation, 11 pour la sécurité, 13 pour la fiabilité, 5 pour la performance, 10 pour les coûts et 4 pour la durabilité. Les fondations restent transversales.

Le terme « groupe » réunit ici les capacités du socle et les questions des Lens. Chaque ligne de **Matrice_AWS_7C.csv** associe une question formulée par l’atelier à la source officielle, aux identifiants de pratiques, à une preuve indicative, à un rôle, aux playbooks, aux risques 7B et aux actes 5L. Ces correspondances sont des propositions de conception. La preuve indicative d’un groupe ne vaut pas validation de toutes ses pratiques.

**Registre_Pratiques_AWS_7C.csv** fournit une ligne par identifiant. Pour une revue, copier les lignes retenues dans le dossier du mandat, conserver la trace des exclusions et renseigner une ligne par variante, pratique et périmètre. Consulter le lien du groupe pour lire les pratiques officielles. Aucun texte de pratique n’est remplacé par la question locale.

## 1. Déterminer la portée

| Variante | Point de départ | Questions à ouvrir selon les faits |
|---|---|---|
| Règles locales sans usage AWS | PB-01, PB-02 et politique interne | Documenter l’absence de dépendance AWS, y compris sur les journaux et secours. |
| Charge AWS classique | Fondations et six piliers | Faire attester les contrôles hérités, identifier les écarts propres à la charge. |
| Recherche avec représentation vectorielle | Examiner le moteur, les modèles réellement appelés et les dérivés | Vérifier quelles pratiques IA sont utiles à l’encodage ou à l’indexation. Ne pas déduire une génération de réponse du seul index. |
| RAG avec réponse générée en parcours fixe | Socle et Lens générative | Examiner la source, la version, les accès, la qualité, le coût et le repli. Justifier les exclusions liées à l’autonomie. |
| Agent qui choisit ses outils à partir des observations | Socle et Lens agentique, ajouter la Lens générative si un modèle génératif intervient | Distinguer lecture, proposition, écriture, plafond de délégation, intervention humaine et preuve d’effet. |
| Architecture hybride | Même sélection selon les fonctions AWS | Pour Entra ID, Kafka et les API locales, rattacher les contrôles à leurs propriétaires et vérifier les interfaces de bout en bout. |

Le type de poste utilisé par l’architecte ne décide pas des Lens de la charge. Déterminer séparément le périmètre de l’atelier si ses propres modèles, outils ou traces sont concernés. Aucun import dans AWS Well-Architected Tool et aucun accès à un compte ne sont requis pour cette étude.

## 2. Conduire la revue

1. **Décrire la décision.** Consigner le mandat, la variante, la région, les versions, l’opération, la classe et les destinations. Identifier les actes visés. Une décision de conception ne permet pas de lancer un pilote.
2. **Demander les preuves communes.** Pour chaque fondation pertinente, demander au propriétaire de plateforme une attestation couvrant le compte, la période et le périmètre. Conserver les exceptions et les responsabilités que l’équipe doit encore exercer.
3. **Examiner les six piliers.** Pour chaque groupe, sélectionner les pratiques applicables à partir de la source. Traiter en priorité les flux critiques. Ne pas fermer le reste par défaut.
4. **Superposer les Lens.** Réutiliser une pièce si elle couvre exactement les versions et le flux visés. Évaluer séparément chaque pratique. Une attestation de région ne qualifie ni les traces, ni l’autorisation d’un outil.
5. **Émettre l’avis.** Pour chaque blocage, préciser le dommage, la preuve absente ou contradictoire, le pilote du traitement, la date convenue et ce qui peut continuer. Réserver toute acceptation du risque à l’autorité compétente. En situation d’incident, traiter PB-11 et L25 en premier.
6. **Réexaminer.** Lors d’une modification de modèle, de source, de droit, d’outil ou de repli, rouvrir les pratiques dépendantes. Documenter la raison de maintenir les autres conclusions.

### États locaux à utiliser

| Champ | Valeurs proposées | Condition |
|---|---|---|
| Applicabilité | À déterminer, applicable, hors périmètre justifié | Une exclusion exige un motif et une validation par le responsable de revue. |
| Preuve | Non examiné, pièce attendue, démontré, écart, contesté | Pour « démontré », consigner une pièce autorisée, sa date, sa version et la conclusion restreinte à sa portée. |
| Décision | Poursuivre l’étude, limiter, différer, soumettre à l’autorité | Préciser la variante et les restrictions. Une dérogation n’efface pas l’écart observé. |

Rendre séparément les nombres de pratiques non examinées, hors périmètre justifié, en écart, contestées et démontrées. Éviter tout pourcentage qui masque un échec critique. Le registre vierge ne contient aucun résultat observé.

## 3. Cas fictif · Un conseiller cherche une procédure

Entra ID est imposé pour l’identité. Kafka alimente un index local. Le registre métier détermine le droit documentaire. L’option B présente des extraits. C ajoute une synthèse Bedrock envisagée. D serait une extension autonome avec outils, hors du mandat actuel. Le collecteur de traces est commun. La route secondaire de C et les champs du collecteur restent inconnus.

| Contrôle ciblé | Preuve à obtenir | Avis sur dossier |
|---|---|---|
| FND02 et SEC03 · identités et permissions | Délégations, rôles de service et contrôle du droit sur chaque document | La connexion seule ne démontre pas l’autorisation de lecture. Examiner R01 et R02 avec L07 et L08. |
| SEC07-BP02 · protection par classe | Filiation des titres, passages, vecteurs et traces, classe confirmée pour chaque destination | Garder la réserve commune à B et C. DA02 et R04, actes L10 et L15. |
| REL04-BP04 · effet unique | Si la mise à jour de l’index modifie un état, rejouer un événement et vérifier l’absence de second effet | Tester également le désordre et le retrait, distincts de la déduplication. DC03 et R03, acte L09. |
| GENREL01-BP01 · capacité de C | Demande de pointe et capacité réellement disponible pour la version et la route | Examiner OP01 avec L13. Aucune conclusion à partir du seul quota nominal. |
| GENSEC04-BP02 · entrées du modèle | Montrer comment une entrée non fiable est validée et comment les instructions restent séparées des pièces | Contrôler R05 pour C avant tout essai sur documents réels. |
| AGENTSEC02-BP01 · autorisation des outils de D | Identité déléguée, opération, ressource, condition de refus et décision externe au modèle | D demeure hors mandat. En cas d’extension, ouvrir PB-05. L21 peut encadrer une investigation. L’écriture exige sa propre autorité. |
| SUS03-BP03 · méthode de calcul | À qualité comparable, mesurer les ressources de la recherche seule puis celles de la synthèse | Le nombre de jetons est un indicateur partiel. Ne pas l’assimiler à une mesure d’émissions. |

**Avis au commanditaire.** Préparer la comparaison fictive B/C si elle est mandatée. Garder l’usage réel en réserve tant que les traces communes restent inconnues. Une preuve nouvelle sur la région de secours lèverait uniquement la réserve correspondante de C. D exige un cadrage distinct. Cette sélection illustre la méthode et ne couvre pas une revue entière.

## 4. Provenance et limites

- [Historique du socle AWS](https://docs.aws.amazon.com/wellarchitected/latest/framework/release-notes.html), [fondations](https://docs.aws.amazon.com/wellarchitected/latest/framework/cloud-foundations.html) et [charges](https://docs.aws.amazon.com/wellarchitected/latest/framework/workloads.html).
- [Annonce AWS et volumes de référence](https://aws.amazon.com/blogs/architecture/announcing-updates-to-the-aws-well-architected-framework-3/).
- [Historique de la Lens générative](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/document-revisions.html) et [historique de la Lens agentique](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/document-revisions.html).

Les identifiants des 57 groupes du socle ont été relevés sur leurs pages de regroupement. Les identifiants des deux Lens ont été comparés aux 69 groupes de l’index antérieur en normalisant le séparateur des identifiants de pratiques. La page GENOPS04 utilise le nom genops4.html. L’égalité des identifiants ne garantit pas celle du contenu. Les empreintes du précédent relevé JSON restent historiques.

Les liens AWS utilisent l’édition courante et peuvent changer. Pour une revue formelle, relever la version effectivement disponible dans l’environnement de l’entreprise, vérifier les fiches détaillées sélectionnées et conserver la source datée selon les règles internes. Pour les dossiers historiques, ne jamais reprendre une conclusion sur la seule égalité d’un code AWS entre éditions. Comparer l’intention et les preuves. La maintenance du référentiel relève du chantier 7F.
