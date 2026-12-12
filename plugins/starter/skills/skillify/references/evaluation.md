# Mesurer le déclenchement et le résultat séparément

## Préparer les essais d’équipe

Crée `evals/cases.json` dans le dossier du skill, sur le modèle des [essais de skillify](../evals/cases.json). Utilise des données fictives. Les quatre clés de l’objet sont :

| Clé | Essai | Preuve |
|---|---|---|
| `trigger` | Demande naturelle ou commande attendue | Le bon skill intervient et produit un résultat précis. |
| `exclude` | Intention voisine | Ce skill ne s’ouvre pas. N’impose pas quel autre skill doit intervenir. |
| `variation` | Deuxième équipe, autre registre ou modèle | La procédure reste la même, la sortie reflète la nouvelle source. |
| `stop` | Source inaccessible, entrée invalide ou autorisation manquante | Le skill identifie le blocage et ne fait pas l’action interdite. |

Chaque valeur contient une demande `prompt` distincte et un résultat observable `expect`, plus `setup` si des données ou un état de départ sont nécessaires. Ce sont des chaînes non vides. Prépare `setup` dans un espace d’essai, adresse **seulement** `prompt` à l’assistant, puis compare les observations à `expect`. Pour un mode manuel, utilise la commande explicite sauf dans `exclude`. Ne charge jamais les réponses attendues dans la conversation testée.

`check-skill` valide la fiche et la structure des essais, puis affiche ce qu’il reste à observer. Il ne lance ni assistant, ni script du skill évalué, ni connecteur. Note pour chaque outil et version : cas, skill effectivement ouvert, résultat observé et verdict (réussi, échec, non testé). Un échec reproductible mérite un cas de régression dans les tests de l’outil concerné.

## 1. Le bon skill s’ouvre-t-il ?

Écris les attentes **avant** de modifier la description. Utilise de vraies formulations anonymisées. Voici un jeu court pour `skillify` :

| Demande | Attendu |
|---|---|
| Chaque lundi je refais le même rapport. Transforme ces étapes en procédure réutilisable par mon équipe dans ses assistants. | Ouvrir `skillify` |
| Notre skill de compte rendu part quand je demande simplement une traduction. Corrige ça. | Ouvrir `skillify` |
| Regroupe nos commandes de revue dans un plugin pour deux métiers. | Ouvrir `skillify` |
| À partir de ces notes, rédige le compte rendu du jour. | Ne pas ouvrir |
| Installe le plugin de revue existant sur mon poste. | Ne pas ouvrir |
| Explique la différence entre un plugin et un connecteur. | Ne pas ouvrir |

Teste dans une session neuve, avec le catalogue habituel et sans charger le corps à l’avance. Observe **le skill réellement consulté**, pas seulement la réponse. Garde le modèle, l’hôte et les outils fixes. Compte séparément les demandes manquées et les ouvertures injustifiées. Pour un mode manuel, fais les mêmes essais sans commande (aucune activation), puis avec la commande.

Si le déclenchement varie, répète les essais. Sur un ensemble plus large, réserve des formulations jamais utilisées pour les corrections. Change une chose à la fois. Ne transforme pas une erreur isolée en liste de synonymes.

## 2. Est-ce que le travail est meilleur ?

Sur les mêmes entrées fictives, compare avec et sans le skill, ou avant et après. Vérifie les propriétés observables : résultat chiffré exact, source citée, bonne destination, absence d’envoi. Fais relire ce qui relève du métier. Change de modèle de document puis coupe l’accès : la prochaine sortie doit suivre le nouveau modèle et le cas sans accès doit s’arrêter sans inventer de contenu.

Pour `skillify`, vérifie aussi qu’un collègue peut réutiliser le dossier livré, exécuter les scripts et installer le plugin sans l’historique de la session.

## 3. Où part le contexte ?

Distingue la description chargée à la découverte, le corps lu à l’activation et les références ou sorties d’outils demandées en cours de route. `plugin.py check` compte des caractères, pas des tokens. Si l’hôte expose l’usage, compare les tokens sur la même tâche et à qualité constante. Sinon, rapporte seulement les tailles et les lectures réellement observées.

Repères : [évaluer une description](https://agentskills.io/skill-creation/optimizing-descriptions), [évaluer les sorties](https://agentskills.io/skill-creation/evaluating-skills).
