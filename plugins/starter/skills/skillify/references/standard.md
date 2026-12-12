# Unkillable Skill Standard · 1

Un collègue doit pouvoir obtenir le résultat sans la conversation d’origine. Une deuxième équipe doit pouvoir changer de données, de modèle ou de destination sans réécrire la méthode. C’est une convention d’équipe, pas une extension obligatoire du format Agent Skills.

## Le contrat : sept réponses, pas sept rubriques

| Question | Ce que le collègue doit pouvoir vérifier |
|---|---|
| Pourquoi ? | Un résultat métier utile et jugeable seul. Une opération jamais demandée séparément reste une étape. |
| Quand ? | Une demande qui doit ouvrir le skill, une demande voisine qui ne doit pas l’ouvrir, ou la commande si l’usage est manuel. |
| Avec quoi ? | Entrées, sources et propriétaires par rôle, droits et outils nécessaires. Distinguer ce qui est facultatif. |
| Comment ? | Les étapes dans l’ordre et la règle qui tranche chaque choix. Si un autre skill prend le relais, préciser ce qu’il reçoit. |
| Jusqu’où ? | Ce qui reste intact, les cas où demander une précision, s’arrêter ou faire valider une action. |
| Quel résultat ? | Forme et destination, par exemple un brouillon distinct du modèle, prêt à relire. |
| Quelle preuve ? | Critères observables, personne qui valide et contrôle à refaire après une modification. |

## Une méthode, plusieurs équipes

1. Dans les consignes du projet, chercher **qui fait foi pour le fait** (ex. le registre des actions) et **où trouver la ressource** (ex. le modèle du comité). Une référence précise du métier prime sur un répertoire générique. En cas de conflit, demander au propriétaire de trancher.
2. Lire la version actuelle avec le compte autorisé. Une source obligatoire absente, ambiguë ou inaccessible bloque l’étape concernée. Un défaut local documenté ne s’applique que si aucune source ne régit ce rôle. Si une entrée facultative manque, signaler la limite et omettre ce qui en dépend.
3. Garder hors du plugin les données réelles, références locales, modèles modifiables et destinations. Avant toute écriture externe, présenter le contenu exact, la destination et le public, obtenir l’accord puis vérifier le résultat dans l’outil. Pour une mise à jour, recontrôler la version et les accès avant d’écrire. Un accord pour préparer ne vaut pas accord pour publier.

## Choisir le moyen le plus léger

Viser **zéro installation supplémentaire sur le poste métier**. Recenser d’abord les capacités de l’assistant et du poste cible. Séparer les outils de maintenance des besoins à l’exécution.

- Pour du jugement ou de la rédaction, garder les instructions en Markdown. Pour accéder au SI, préférer un connecteur autorisé existant, par exemple via MCP.
- Pour un calcul, une conversion ou un contrôle reproductible, privilégier ce qui est déjà fourni. À disponibilité égale : JavaScript sans paquet pour JSON ou HTML, Python standard pour données structurées comme un CSV, Bash pour un enchaînement simple sur un parc compatible. Un navigateur ne prouve pas la présence de Node.js ; vérifier aussi les commandes appelées par le shell.
- Avant d’utiliser un script, vérifier la commande et la version dans **l’environnement de l’agent** puis exercer un petit cas connu. Si l’outil manque, utiliser seulement une alternative validée pour ce résultat ou arrêter l’étape en nommant le prérequis. Ne pas installer implicitement, improviser un calcul ni envoyer les données ailleurs. Pour un besoin partagé, proposer à la DSI un outil central autorisé. Justifier tout paquet tiers, sa version et qui le fournit.

## Ce qui accompagne une distribution d’équipe

- `SKILL.md` : instructions autonomes. Dans le profil portable du starter, seulement `name` et `description` sur une ligne chacun dans l’en-tête ; description de 250 caractères au plus. Dans le corps, une ligne `**Prérequis :** …` ou `**Needs:** …` précise les accès et les capacités, les versions utiles et les options. Les autres langues peuvent utiliser le libellé `**Needs:**` suivi du texte localisé. [Activation manuelle ou naturelle](activation.md) : choisir avant d’écrire.
- `references/` pour les branches peu fréquentes, `scripts/` pour les opérations déterministes, `assets/` pour les ressources techniques stables. Ne créer que les dossiers utiles. Les chemins internes partent du dossier du skill, jamais du poste de l’auteur.
- `evals/cases.json` : [quatre essais fictifs](evaluation.md), à conserver avec la procédure sans les charger à l’usage. Un brouillon personnel peut commencer avec sa fiche seule ; le dossier destiné à une équipe inclut les essais.

Le référent du plugin vérifie la structure et l’installation. Un utilisateur métier compare les résultats, y compris les refus, sur les environnements annoncés. Noter séparément les contrôles passés, les échecs et ce qui n’a pas été essayé. Corriger puis rejouer avant de [distribuer](architecture.md).
