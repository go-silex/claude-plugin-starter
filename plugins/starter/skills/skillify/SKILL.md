---
name: skillify
description: "Transforme une procédure récurrente en skill réutilisable, crée ou étend un plugin d’équipe et corrige les skills trop longs ou mal déclenchés. Pour exécuter la procédure une seule fois, utilise plutôt le skill métier."
---

# Skillify

Livre une procédure qu’un collègue peut exécuter sans disposer de cette conversation. Réponds dans la langue de l’équipe. Travaille dans le dépôt cible, pas dans le cache du plugin installé. Les chemins ci-dessous sont relatifs à ce `SKILL.md`.

## 1. Partir d’un cas réel

Relis une exécution réussie et ses corrections. Identifie la demande, les entrées, la sortie observable, qui la valide et une demande voisine qui doit rester hors périmètre. Demande seulement les éléments qui changeraient la solution. Pour une simple question de méthode, réponds sans créer de fichiers.

Cherche l’équivalent dans le catalogue et les commandes existantes. Améliore le skill qui a déjà cette responsabilité. Une préférence personnelle reste dans la configuration de l’utilisateur. Une étape sans demande autonome reste une étape, une référence ou un script. Ne crée un autre skill que si quelqu’un doit pouvoir l’appeler séparément.

## 2. Séparer la procédure de ses entrées

Fais le test d’une deuxième équipe. Qu’est-ce qui changerait sans changer le métier ?

- **Dans Git** : le déroulé commun, les contrôles, le code reproductible, les exemples fictifs. Regroupe les skills par métier et public d’installation, pas par client.
- **Hors du plugin** : noms, règles locales, données, charte, modèles modifiables et destinations. Pour chaque entrée, donne un rôle, un propriétaire et le moyen de résoudre sa source depuis le contexte du projet. Si la source manque, est ambiguë ou inaccessible, demande la référence ou l’accès. Ne recrée pas une copie de référence.
- **Connecteur** : sépare lecture, préparation et action externe. Avant une écriture, montre l’objet, la destination et les destinataires, obtiens l’accord puis vérifie le résultat dans l’outil. L’invocation du skill ne vaut pas accord.

## 3. Construire le skill

Choisis le mode **détectable** ou **manuel** avant d’écrire. Pour un mode manuel, un conflit de déclenchement ou une cible multi-outils, applique [les règles d’activation](references/activation.md).

1. Nomme le dossier et le champ `name` avec le même identifiant court en minuscules séparées par des tirets. Dans `SKILL.md`, mets une `description` sur une ligne entre guillemets : action et objet d’abord, une intention par cas distinct, une exclusion si deux skills se ressemblent. En mode manuel, écris le libellé que la personne cherche dans le menu.
2. Écris le chemin courant en verbes d’action. Précise le résultat attendu, les points d’arrêt et la preuve de fin. Ne recopie ni le manuel des outils ni la conversation d’origine. Déplace un cas rare dans `references/` avec un lien direct qui dit **quand** le lire.
3. Confie les calculs, conversions, validations et générations répétitives à `scripts/` quand cela évite de relire des données ou de réécrire du code. Définis les entrées, la commande et une sortie courte. L’agent exécute le script, sans charger son code à chaque demande ; il garde le jugement métier. Exerce le cas nominal et une erreur réelle.
4. Pour initialiser, étendre ou migrer un plugin, suis [le parcours de distribution](references/architecture.md). Pour un skill autonome, livre uniquement les fichiers nécessaires à ce skill.

## 4. Éprouver avant de livrer

Teste une demande naturelle, un faux ami et un changement de contexte métier sans retoucher le skill. Vérifie la sortie et l’absence d’action non autorisée. Pour optimiser un skill existant ou valider un déclenchement, applique [le protocole de comparaison](references/evaluation.md).

Indique les fichiers livrés, comment invoquer le skill, la source à configurer et les contrôles réellement passés. Distingue manifeste valide, chargement, déclenchement observé et qualité du résultat. Ne publie rien sans demande explicite.
