# M4 · Fiche de revue de réalisation

**D08 · Étude fictive sans résultat mesuré.** A désigne le parcours actuel, B la recherche avec références sans génération et C la synthèse citée. D08 · flux C1 désigne le partage expurgé vers la revue. Ne reprendre de D01 ni les mesures ni les autorisations.

**Usage futur · D08 · Aucune pièce de réalisation examinée.** Ce support matérialise ce que l’architecte demandera aux équipes si une phase de réalisation est autorisée. Les éléments ci-dessous sont des questions de conception. Aucun accès à du code, à une plateforme ou à des données réelles n’est requis pour cette revue sur dossier.

## 1 · Circonscrire l’examen

Consigner le mandat, la variante, l’opération métier, la décision d’architecture applicable, la version étudiée, le propriétaire, le relecteur et les pièces que chacun est autorisé à consulter. La preuve peut prendre la forme d’une attestation contrôlée lorsque le lecteur ne peut consulter la pièce source.

## 2 · Relier la conception à une preuve observable

| Objet de revue | Question posée à l’équipe | Preuve attendue ultérieurement | Motif pour rouvrir l’avis |
|---|---|---|---|
| Code applicatif et règles d’accès | À quel moment un titre devient-il visible ? | Référence de la révision et revue ciblée du parcours B3, cas autorisé et refusé sur la même pièce. | Un titre apparaît avant que son droit soit vérifié. |
| Intégration au registre et à Kafka | Quelle version prévaut en cas de doublon ou de retard ? | Contrat d’interface et chronologie expurgée des versions à la source et dans la projection B2. | Un état ancien peut réactiver un droit retiré. |
| Modèle, prompt, index et filtre | Peut-on retrouver la configuration qui a servi à l’évaluation ? | Identifiants de versions et comparaison par segment sur des cas communs. | Un composant a changé après la campagne. |
| Destinations et traces | Où passent la requête, le repli, le journal et les dérivés ? | Cartographie B4 et B6, classes applicables et autorisations datées. | Une route est inconnue ou la trace révèle une information protégée. |
| Déploiement | Quel changement exact doit être examiné et qui décide de l’ouverture ? | Différence entre versions, objectifs de charge, conditions de suspension et avis attendu en L28. | La révision proposée diffère de la révision examinée. |
| Reprise | Quelle version et quelles restrictions restent valides après un incident ? | Scénario de reprise, droits actualisés, contrôle du témoin et accord distinct L26. | Le retour arrière réintroduit une version devenue interdite. |

## 3 · Trame d’un écart

Pour chaque écart, inscrire la référence du flux, le comportement prévu, l’observation, la pièce de preuve, la portée, le traitement attendu, le responsable et la condition de clôture. Distinguer un défaut observé d’une preuve indisponible.

**Exemple sur dossier.** B et C pourraient partager une même destination de traces. Le constat reste indéterminé pour K10 et K15. Demander à la plateforme une vue des routes propres et communes. Conserver la préparation du comparatif fictif et ajourner le passage aux données réelles pour les flux non établis. L10 et L15 restent à instruire avant L28.

## 4 · Sortie pour le comité

Présenter les variantes recevables, les éléments écartés, les preuves manquantes et la meilleure objection à la recommandation. Distinguer l’avis technique de la décision d’ouverture. Mentionner la date et la règle imposant une nouvelle revue.
