# Confinement d'incident, changements de version et capitalisation (`PB-09`, `PB-11`, `PB-12`, `PB-14`)

Référence chargée par [`SKILL.md`](../SKILL.md). S'appuie sur [`adaptive-interaction-policy.md`](../../../../framework/policies/adaptive-interaction-policy.md) et [`expert-discovery-policy.md`](../../../../framework/policies/expert-discovery-policy.md).

---

## 1. Confinement et reprise après incident (`PB-11`, `L25` / `L26`)

Lorsqu'un incident est détecté avant ou pendant une relève (restitution après révocation `RSK-R02`, donnée réelle en profil synthétique, exposition non autorisée) :
1. **Confiner avant de diagnostiquer :** suspendre le flux exposé (ou basculer vers un repli vérifié sans contenu protégé). Ne pas attendre la cause racine pour stopper l'exposition.
2. **Préserver les preuves sans purge destructrice (`RSK-R04`) :** consigner références des traces, versions, horodatages avec fuseau et décisions d'habilitation sans copier le passage confidentiel dans le dossier d'analyse.
3. **Séparer les causes probables (`PB-11`) :** distinguer (a) autorité courante, (b) retard de projection/index (`RSK-DC01`) et (c) cache périmé (`RSK-DC04`), ainsi que l'impact sur tout composant partagé entre variantes.
4. **Condition de reprise (`L26`) :** aucune reprise sans cause localisée, correction versionnée, rejeu négatif (compte révoqué) **et** témoin positif (utilisateur autorisé), et décision nominative `L26`.

---

## 2. Changement de modèle, de corpus ou de veille (`PB-09`, `PB-12`, `7F`)

Toute modification d'un élément de la version livrable impose de **rouvrir les conclusions dépendantes** lors de la reprise :
- **LLM / modèle :** changement d'identifiant de modèle, fournisseur, région, routage, consignes ou garde-fous → ré-évaluation et qualification de version (`L18`).
- **RAG / recherche :** changement de corpus, découpage, embeddings, index ou politique de droits → rejeu des tests de fraîcheur et de révocation (`L08`/`L09`/`L12`).
- **Agent / outils :** ajout d'un outil ou extension d'autorité → re-qualification complète (`L04`/`L21`/`L22`).
- **Réserve `F10` (si AWS) :** une annonce publique de veille (`PB-12`) ne prouve jamais la disponibilité en compte, la résidence ni la conformité.

---

## 3. Partage borné des leçons (`PB-14`, `L06` / `L19` / `L27`)

- **Séparation stricte :** une leçon tirée d'un mandat reste confinée à son périmètre autorisé.
- **Partage hors mandat :** exige expurgation, classification, autorisation de partage (`L06`) et admission de la cible (ou `L19` vers l'atelier).
- **Modification du framework :** uniquement par décision distincte **`L27`** ; aucune modification automatique d'un catalogue ou d'une compétence.
