---
name: skillify
description: "Transforme une procédure récurrente en skill réutilisable, crée ou étend un plugin d’équipe et corrige les skills trop longs ou mal déclenchés. Pour exécuter la procédure une seule fois, utilise plutôt le skill métier."
---

# Skillify

Livre une procédure qu’un collègue peut exécuter sans disposer de cette conversation. Réponds dans la langue de l’équipe. Pour une simple question de méthode, réponds sans créer de fichiers.

**Prérequis :** un cas réel anonymisé et l’accès au projet cible, pas au cache du plugin installé. L’entretien ne demande aucun moteur local. Pour générer un catalogue ou lancer les contrôles fournis, vérifier Python 3.7+ (bibliothèque standard) dans l’environnement de maintenance. S’il manque, proposer la fiche et signaler les opérations non réalisées, sans installer d’outil.

## 1. Partir d’un cas réel

Avant de créer ou de réviser un skill, applique l’[Unkillable Skill Standard](references/standard.md). Compare une exécution réussie à ses corrections. Pour les réponses encore inconnues, interroge la personne qui fait le travail, une décision à la fois. Si « c’est prêt » reste vague, fais comparer deux sorties. Arrête l’entretien quand les sept réponses sont vérifiables.

Cherche l’équivalent dans le catalogue et les commandes existantes. Améliore le skill qui a déjà cette responsabilité. Une préférence personnelle reste dans la configuration de l’utilisateur. Une étape sans demande autonome reste une étape, une référence ou un script. Ne crée un autre skill que si quelqu’un doit pouvoir l’appeler séparément.

## 2. Séparer la procédure de ses entrées

Simule une deuxième équipe : autre registre, autre modèle, autre destination. Fais préciser le rôle et le propriétaire de chaque entrée. Si seuls les emplacements changent, propose une mise à jour des consignes du projet, sans dupliquer le skill. Ne crée pas de copie locale d’une source inaccessible.

Écris les [quatre essais](references/evaluation.md) avant de régler la description. Le dossier `evals/` appartient au skill créé, pas à l’environnement d’exécution. Choisis l’outil le plus léger qui donne le résultat attendu sur les postes visés.

## 3. Construire le skill

Choisis le mode **détectable** ou **manuel** avant d’écrire. Pour un mode manuel, un conflit de déclenchement ou une cible multi-outils, applique [les règles d’activation](references/activation.md).

1. Nomme le dossier et le champ `name` avec le même identifiant court en minuscules séparées par des tirets. Dans `SKILL.md`, mets une `description` sur une ligne entre guillemets : action et objet d’abord, une intention par cas distinct, une exclusion si deux skills se ressemblent. En mode manuel, écris le libellé que la personne cherche dans le menu.
2. Inscris la ligne de prérequis du standard, puis écris le chemin courant en verbes d’action. Précise entrées, sortie, points d’arrêt et preuve de fin. Déplace un cas rare dans `references/` avec un lien direct qui dit **quand** le lire.
3. Confie les calculs, conversions, validations et générations répétitives à `scripts/` quand cela évite de relire des données ou de réécrire du code. Définis les entrées, la commande et une sortie courte. L’agent exécute le script, sans charger son code à chaque demande ; il garde le jugement métier. Exerce le cas nominal et une erreur réelle.
4. Pour initialiser, étendre ou migrer un plugin, suis [le parcours de distribution](references/architecture.md). Pour un skill autonome, livre uniquement les fichiers nécessaires à ce skill.

## 4. Éprouver avant de livrer

Pour le profil portable d’équipe, lance `python3 "<skillify>/scripts/plugin.py" check-skill "<dossier-du-skill>"` depuis les vrais chemins. Le premier chemin part de ce `SKILL.md`. Fais rejouer les quatre essais dans des conversations neuves sur les cibles annoncées, puis fais valider le résultat par le métier. Corrige les écarts et rejoue les essais concernés avant de proposer la distribution.

Indique les fichiers livrés, comment invoquer le skill, la source à configurer et les contrôles réellement passés. Distingue manifeste valide, chargement, déclenchement observé et qualité du résultat. Ne publie rien sans demande explicite.
