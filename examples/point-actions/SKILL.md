---
name: point-actions
description: "Prépare le bilan des actions en retard pour un comité à partir d’un export daté. Ne crée pas de tâche et ne relance personne."
---

# Préparer un point d’avancement

1. Résous trois entrées dans le contexte du projet : date de référence, export CSV du registre des actions et modèle du comité maintenu par le métier. En cas d’ambiguïté, demande l’entrée manquante. Lis le modèle à la source, par exemple dans Drive ou SharePoint. Si l’accès manque, indique quoi débloquer et arrête-toi. N’utilise pas un ancien compte rendu comme modèle de remplacement.
2. Sur un export local autorisé, lance `python3 scripts/bilan.py <export.csv> <AAAA-MM-JJ>` depuis le dossier du skill, en citant les chemins contenant des espaces. Le CSV UTF-8 séparé par des virgules contient `id,echeance,statut` ; chaque ID est unique, les dates sont au format indiqué et le statut vaut `ouverte` ou `close`. Une action ouverte n’est en retard qu’après son échéance. En cas d’erreur, demande la correction de la ligne signalée. Ne charge pas le CSV entier dans la conversation.
3. Dans un brouillon distinct, reprends la structure du modèle et renseigne les nombres d’actions ouvertes, closes et en retard, la date et la source. Les retards font partie des actions ouvertes. N’invente pas de cause ou de responsable. Vérifie que le total vaut ouvertes + closes et que les retards ne dépassent pas les ouvertes.
4. Présente le brouillon pour relecture. Le registre et le modèle restent inchangés. Aucun message, aucune publication.
