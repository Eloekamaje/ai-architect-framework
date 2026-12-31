# Missions, playbooks et expertises

La mission principale vient du catalogue de l’atelier. Les profils indiquent les expertises mobilisables selon le contexte. La présence d’un rôle dans le tableau ne déclenche aucune délégation.

## M1 · Concevoir une solution

| Playbook | Résultat attendu | Expertises possibles |
|---|---|---|
| [PB-01 · Qualifier une opportunité](03_Playbooks/PB-01.md) | Fiche de valeur et option minimale | SOL, IA, ENT, DATA, RESP, FIN, REX |
| [PB-02 · Concevoir la solution](03_Playbooks/PB-02.md) | Schéma et arbitrages | SOL, ENT, AWS, SEC, DATA, DIST, OPS, REX |
| [PB-04 · Concevoir un RAG](03_Playbooks/PB-04.md) | Flux documentaire et tests | SOL, IA, AWS, SEC, DATA, DIST, RESP, REX |
| [PB-05 · Délimiter un agent](03_Playbooks/PB-05.md) | Contrat d’autonomie | SOL, IA, AWS, SEC, DIST, RESP, OPS, REX |

## M2 · Faire évoluer les références

| Playbook | Résultat attendu | Expertises possibles |
|---|---|---|
| [PB-10 · Créer une référence](03_Playbooks/PB-10.md) | Fiche de référence candidate | SOL, ENT, AWS, DATA, REX |

## M3 · Guider les choix technologiques

| Playbook | Résultat attendu | Expertises possibles |
|---|---|---|
| [PB-03 · Comparer les technologies](03_Playbooks/PB-03.md) | ADR et condition de révision | IA, ENT, AWS, DIST, FIN, REX |

## M4 · Accompagner du prototype à la production

| Playbook | Résultat attendu | Expertises possibles |
|---|---|---|
| [PB-06 · Évaluer le prototype](03_Playbooks/PB-06.md) | Bilan chiffré et prochain essai | IA, AWS, DATA, RESP, FIN, OPS, REX |
| [PB-09 · Préparer la mise en service](03_Playbooks/PB-09.md) | Avis de préparation par étape | AWS, SEC, DIST, FIN, OPS, REX |
| [PB-11 · Analyser un incident](03_Playbooks/PB-11.md) | Chronologie et test de régression | SEC, DATA, DIST, OPS, REX |

## M5 · Intégrer les contrôles

| Playbook | Résultat attendu | Expertises possibles |
|---|---|---|
| [PB-07 · Revoir une architecture](03_Playbooks/PB-07.md) | Registre et avis contradictoire | SOL, IA, ENT, AWS, SEC, DATA, DIST, RESP, OPS, REX |
| [PB-08 · Évaluer les risques](03_Playbooks/PB-08.md) | Matrice des contrôles | SEC, DATA, RESP, REX |

## M6 · Faire évoluer la pratique

| Playbook | Résultat attendu | Expertises possibles |
|---|---|---|
| [PB-12 · Conduire une veille](03_Playbooks/PB-12.md) | Note d’impact pour décideur | IA, ENT, AWS, FIN, REX |
| [PB-14 · Capitaliser](03_Playbooks/PB-14.md) | Leçon candidate et date de revue | IA, DATA, RESP, FIN, OPS, REX |

## Extension · Architecture en chef

| Playbook | Résultat attendu | Expertises possibles |
|---|---|---|
| [PB-13 · Instruire une stratégie](03_Playbooks/PB-13.md) | Options de trajectoire | ENT, FIN, REX |

## Profils et limites

| Code | Expertise | Limite du rôle |
|---|---|---|
| SOL | Architecture de solution | Confier la politique de droits à SEC et la mesure du gain à IA. |
| IA | Architecture IA et évaluation | Ne jamais conclure à la conformité des données ou des droits à partir du score de qualité. |
| ENT | Architecture d’entreprise | Ne publie aucun standard. L’autorité PB-13 reste décisionnaire. |
| AWS | Architecture AWS et revue Well-Architected | N’accorde aucune permission de transfert. Ne déclare pas une revue AWS officielle. |
| SEC | Sécurité et gestion des identités | Ne déduit jamais un droit documentaire du seul succès de la connexion. |
| DATA | Architecture et gouvernance des données | L’expert propose un classement. Le propriétaire de l’information le confirme. |
| DIST | Systèmes distribués et cohérence | Un délai de propagation mesuré ne garantit pas le respect d’un retrait de droit. |
| RESP | IA responsable et maîtrise des impacts | Un écart entre segments de complexité ne suffit pas à établir un biais démographique. |
| FIN | FinOps et coût complet | Une option moins chère reste éliminée si un critère critique échoue. |
| OPS | Exploitation et résilience | Ne fixe pas les objectifs de disponibilité à la place du métier. |
| REX | Revue contradictoire indépendante | Ne reçoit aucun avis des autres rôles. L’indépendance organisationnelle doit être vérifiée par le commanditaire. |
