# Orchestration des mandats · v0.19

> **Laboratoire historique.** Les commandes illustrent une expérience antérieure. La revue 6B se déroule sur dossier, sans exécution.

**Chantier 2 sur 5 · Laboratoire synthétique · Planification en lecture seule**

L’orchestrateur propose le travail de l’architecte. Le décideur garde la main sur la suite. Aucune exécution de playbook, délégation à un expert, opération AWS ou écriture métier ne découle du plan.

## Essai en cinq minutes

Extraire le kit, ouvrir sa racine et lancer avec Python 3.9 ou ultérieur.

    python3 atelier.py --orchestrer D03 clara 2026-12-29
    python3 atelier.py --orchestrer D03 clara 2026-12-29 incident
    python3 atelier.py --orchestrer-json D03 clara 2026-12-29 derive
    python3 atelier.py --orchestrer D02 bob 2026-12-29
    python3 atelier.py --orchestrer D01 alice 2026-12-29

Sans date, l’atelier utilise la date de Toronto. Les mandats de démonstration expirent le 1er avril 2027, date exclue. Les fichiers de référence dans orchestration sont des sorties reproductibles, sans rôle dans le calcul.

## Décider du prochain travail

| Situation | Parcours ou question | Motif |
|---|---|---|
| D01, incident de révocation ouvert | PB-11 → PB-08 → PB-07 | Comprendre l’incident, contrôler les droits et demander une revue avant reprise |
| D02, seuil manquant | Quelle mesure et quel seuil définissent le succès ? | Le critère d’un autre dossier ne peut pas servir de réponse |
| D03, architecture documentaire | PB-08 → PB-01 → PB-03 → PB-02 → PB-04 → PB-07 | Examiner le risque, la valeur, les technologies, les flux et le RAG avant la revue |
| D03, dérive simulée | Ajouter PB-06 avant la revue | Rejouer les mesures à périmètre comparable |
| D03, action autonome envisagée | Demander si le système choisit ses actions | Le mandat prévoit une consultation en lecture seule |
| D03, incident simulé | Suspendre la conception et recentrer la revue | Un test critique prime sur le travail de conception |

La liste est un ordre de présentation. Chaque étape indique ses véritables prérequis. Les expertises décrivent les compétences requises, sans créer d’agent. Une étape de préparation à la production ne donne aucun droit de déploiement.

## Du besoin au parcours

Le moteur rouvre le mandat via mandats_locaux.py à chaque appel. Il vérifie les pièces et utilise les indicateurs du manifeste. Toute demande rejetée s’arrête avant la production du plan. Les questions de contexte sont reprises du chantier 1. Une suspension déclarée prime sur les signaux facultatifs. Si le contexte est aussi incomplet, le moteur affiche les questions sans proposer d’étapes.

Quand le cadrage est suffisant, le moteur combine les playbooks déclarés, des expressions françaises repérées dans la décision et les prérequis du catalogue. Ces règles peuvent mal interpréter une négation ou laisser passer une formulation inattendue. Revoir les motifs avec l’architecte. Les choix techniques existants sont conservés comme critères du mandat. Leur compatibilité reste à démontrer dans les playbooks.

Pour D03, vérifier avec l’équipe identité le passage d’Entra ID aux autorisations documentaires. Simuler une projection Kafka en retard avec droits retirés. Comparer la recherche seule et le RAG sur le même corpus. La cible AWS appelle une revue des six piliers et du Generative AI Lens. Une éventuelle autonomie de la cible nécessiterait un cadrage complémentaire. Le plan ne mesure pas la conformité aux Lens.

## Révision et entretien

Les signaux acceptés sont incident, derive, cout, nouveaute, production, retour et action. Un seul signal facultatif est accepté par appel. Le champ revision compare le résultat à la proposition initiale déterministe du même mandat. Les scénarios sont indépendants et ne modifient jamais le dossier. Une simulation d’incident disparaît à l’appel suivant sans signal. Consigner tout incident réel dans les blocages du manifeste avant de poursuivre.

Pour répondre à D02, faire confirmer le seuil par le métier. Préparer une révision du manifeste avec la réponse dans contexte.succes selon Mandats.md. Renouveler les références des pièces si la version change. Faire contrôler l’empreinte et la portée, puis relancer la commande. Aucun historique de conversation n’est conservé.

## Avis facultatif d’un modèle local

La ligne de commande fonctionne uniquement avec les règles. En Python, un hôte de confiance peut fournir une fonction locale qui reçoit une consigne texte et renvoie du JSON. Seul le manifeste D03 de démonstration autorise explicitement cet avis via plan.avis_local. L’adaptateur transmet la décision synthétique et les codes admissibles. Les pièces, l’acteur et les systèmes internes ne sont pas ajoutés au message. Vérifier le contenu de la décision avant tout branchement.

Exemple reproductible avec une réponse simulée.

    from avis_modele import adaptateur
    from orchestrateur import orchestrer, markdown

    def simulation(consigne):
        return '{"ajouts":["PB-06"]}'

    resultat = orchestrer("D03", "clara", "2026-12-29",
                           conseil=adaptateur(simulation))
    print(markdown(resultat))

L’avis ne peut proposer que trois ajouts au maximum, sans modifier le mandat. Les réponses hors format, trop longues ou hors liste sont écartées en bloc. En cas d’exception, les règles locales restent applicables. L’hôte demeure responsable du confinement, du délai maximal et du budget du générateur. Aucun modèle réel n’est inclus ou évalué.

## Contrat pour la délégation future

Le JSON contient l’identité du mandat, les exclusions, les blocages, les questions, les étapes et leurs motifs, prérequis, expertises, livrables et réserves. Les champs execution et validation_humaine restent respectivement faux et vrai. La prochaine étape devra contrôler chaque délégation à la source et remettre à chaque expert les seules pièces nécessaires. Une sortie JSON enregistrée ne confère aucune autorisation.

Le dispositif reste une simulation locale. L’identité est déclarée, les fichiers sont accessibles sur le poste et les anciennes commandes sont indépendantes. Ne pas utiliser de données réelles. Pour rejouer les contrôles ciblés, lancer python3 -m unittest test_orchestrateur test_mandats.
