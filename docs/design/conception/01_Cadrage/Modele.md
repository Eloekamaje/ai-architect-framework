# Métamodèle de travail

Un **mandat** décrit une responsabilité confiée. Une **décision** est un choix précis attendu d’une autorité. Une **charge de travail** est le système que l’on examine. Un mandat peut conduire à plusieurs décisions et chaque version du système peut faire l’objet d’une nouvelle revue.

| Relation | Cardinalité et règle |
|---|---|
| Dossier → mandat, décision attendue, mission | Un mandat et une décision principale par dossier. Identifier séparément les actes préparatoires, leurs preuves, leur portée et leur autorité. Toute nouvelle décision autonome ouvre un dossier lié. Une mission principale, zéro ou plusieurs contributions. |
| Mission → playbook → compétence | Plusieurs parcours par mission. Chaque parcours ordonne des opérations et nomme ses compétences. Un outil réalise une opération bornée. |
| Besoin → exigence → critère | Une exigence a une origine. Un critère précise unité, seuil, population et version avant le test. |
| Option → capacité → réalisation | Plusieurs options peuvent couvrir la même capacité. Lier les services AWS à la réalisation et conserver les alternatives sans IA. |
| Charge de travail → Lens → pilier → question → pratique | Enregistrer la version et le périmètre. Si la liste complète manque, la revue reste partielle. |
| Risque → contrôle → test → preuve | Plusieurs tests peuvent étayer un contrôle. Chaque preuve précise source, portée, date et version. Une déclaration sans pièce demeure à vérifier. |
| Avis → décision humaine → résultat → leçon | L’avis peut rester sans décision. Le résultat réel est distinct d’une prévision. Une leçon reste candidate jusqu’à validation. |

## Exemple de traçabilité

Dossier D01, option C1, exigence locale E1 de confidentialité. Risque R1 de restitution d’une procédure après révocation. Contrôle C-DOC de vérification des droits documentaires. Test T1 de révocation entre deux demandes dans la même session. Preuve attendue P1 de refus, absente. Conclusion inconnue. L’avis reste réservé. GENSEC01 traite l’accès au point de terminaison du modèle, qui nécessite son propre contrôle. Les deux preuves ne sont pas interchangeables.

## Ce que le prototype exécute

Le fichier mandat.json donne l’identité du dossier, la décision, les tâches et le contexte. Le catalogue relie chaque playbook à ses missions et compétences. Le programme construit le plan et examine les mesures agrégées si elles sont fournies. Les relations avec les pièces, les contrôles, les approbations et les résultats réels restent documentaires dans cette version. Documenter les références dans Dossier.md. Une nouvelle version invalide la transposition automatique des preuves.
