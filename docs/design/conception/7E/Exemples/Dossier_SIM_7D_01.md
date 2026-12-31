# SIM-7D-01 · Quelle recherche approfondir ?

**Projet ADR-SIM-01 · 30 décembre 2026 · Données fictives · Décision non prise**

## Demande au commanditaire

Autoriser la préparation d’une nouvelle campagne indépendante comparant A et B. Conserver A comme témoin. Le budget de la prochaine campagne et sa date restent à convenir. Les 40 CAD représentent l’écart simulé de traitement de 1 000 demandes. Ils ne constituent aucune demande de financement.

## Périmètre technique proposé

A recherche des termes et applique des filtres. B combine la recherche lexicale et la recherche vectorielle. Les deux restituent des extraits sans génération. Dans l’hypothèse d’une implantation hybride, Entra ID identifie le lecteur, le service métier vérifie ses droits et Kafka peut distribuer des mises à jour de l’index. Ces choix techniques illustrent une proposition à confirmer avec l’entreprise. Le calcul 7D ne démontre aucune performance propre à ces produits.

| Flux à instruire | Parcours et risque | Preuve attendue avant usage réel |
|---|---|---|
| F01 · Identité | Session vers le portail. R01 si la connexion est assimilée au droit de lecture. | L07, décisions opposées sur la même ressource pour deux profils. |
| F02 · Indexation | Version de procédure vers les index. DC03 si un ancien événement réactive un retrait. | L09, démonstration du traitement d’un doublon et d’une version tardive. |
| F03 · Restitution | Contrôle du titre et de l’extrait avant exposition. R02 et DC04 lors d’un retrait en session. | L08, refus du lecteur révoqué et réussite du témoin habilité. |
| F04 · Dérivés | Vecteurs et traces. DA02 et R06 si la classe ou la destination manque. | L10 et L15, inventaire daté des destinations, replis et durées. |

Si la voie vectorielle tombe, ne revenir à A que si les droits, traces et dépendances communes restent admissibles. En cas de perte du registre des habilitations, suspendre les lectures protégées. La qualification de la simulation ne vaut aucune autorisation pour un flux réel.

## Comparatif et objection

| Variante | Technique | Travail humain | Total CAD | Succès / 1 000 | Avis |
|---|---:|---:|---:|---:|---|
| A · Lexicale | 320 | 800 | 1 120 | 948 | Témoin |
| B · Hybride | 500 | 660 | 1 160 | 966 | À confirmer |
| C · Synthèse compacte | 390 | 460 | 850 | 962 | Erreur critique |
| D · Synthèse étendue | 710 | 550 | 1 260 | 972 | Repli inconnu |

B augmente le coût technique de 180 CAD et réduit de 140 CAD le travail humain valorisé. La variation nette est de 40 CAD. Sans conversion démontrée du temps libéré en économie, aucune baisse du budget de personnel ne peut être annoncée.

**Objection.** A coûte moins cher par succès et résout 12 demandes que B échoue à traiter. B en récupère 30 autres. Examiner les 12 pertes une à une, dont quatre exceptions. Sans cette analyse, le gain net de 18 peut masquer un dommage concentré. Les 22 échecs communs demandent une étude distincte du corpus.

**Point de bascule.** Sous les taux et coûts constants de 7D, le plafond fictif de 3 CAD par gain place le seuil à environ 8,33 % d’exceptions. À 5 %, B coûte 3,33 CAD par gain et A reste préférable. À 20 %, B coûte 2,22 CAD par gain. Recalculer avec des coûts par segment si la composition modifie le travail humain.

## Conditions de retour au comité

| Responsable proposé | Pièce à remettre | Décision conditionnelle |
|---|---|---|
| Métier | Fréquence des exceptions, gravité des pertes et validation des seuils avant le prochain lot | Confirmer la population et l’erreur éliminatoire. |
| Évaluation | Lot inédit, mêmes droits et mêmes versions de documents pour les deux moteurs | Comparer 95 % minimum sur les cas courants et 90 % sur exceptions si ces seuils fictifs sont reconfirmés. Aucun échec critique admis. |
| FinOps | Coût complet par segment et analyse de sensibilité | Vérifier le plafond reconfirmé. Si le gain est nul ou négatif, comparer directement pertes et coûts. |
| Architecte et relecteur indépendant | Avis contradictoire sur les 12 cas perdus et les flux communs | Revenir avec un avis limité à la campagne. Ouvrir un autre dossier pour tout pilote. |

**Sources internes** — SIM-7D-01, version 0.44, tableau Comparatif_Fictif_7D.csv pour les totaux et Methode_Comparaison_7D.md pour les résultats appariés. Le dossier G02 et la présente proposition G04 restent à viser par les autorités du mandat.
