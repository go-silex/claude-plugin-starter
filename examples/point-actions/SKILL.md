---
name: point-actions
description: "Prépare le bilan des actions en retard pour un comité à partir d’un export daté. Ne crée pas de tâche et ne relance personne."
---

# Préparer un point d’avancement

**Prérequis :** date de référence, export CSV local autorisé, accès en lecture au modèle courant et Python 3.7+ sans paquet tiers pour le calcul. Vérifie `python3 --version` ou `py -3 --version` sous Windows. Si aucun moteur compatible n’est fourni, demande un environnement autorisé et arrête le calcul. N’installe rien et ne transfère pas le registre.

1. Confirme la date et identifie dans les consignes du projet le registre des opérations et le modèle du comité maintenu par la communication. En cas d’ambiguïté, demande quelle référence fait foi. Lis le modèle à la source, par exemple dans Drive ou SharePoint. Si l’accès manque, indique quoi débloquer et arrête-toi. N’utilise pas un ancien compte rendu comme modèle de remplacement.
2. Avec le moteur vérifié, lance `python3 scripts/bilan.py "<export.csv>" <AAAA-MM-JJ>` depuis le dossier du skill (remplace `python3` par `py -3` si nécessaire). Le CSV UTF-8 séparé par des virgules contient `id,echeance,statut` ; chaque ID est unique, les dates sont au format indiqué et le statut vaut `ouverte` ou `close`. Une action ouverte n’est en retard qu’après son échéance. En cas d’erreur, arrête-toi et demande la correction de la ligne signalée. Ne charge pas le CSV entier dans la conversation.
3. Dans un brouillon distinct, reprends la structure du modèle et renseigne les nombres d’actions ouvertes, closes et en retard, la date et la source. Les retards font partie des actions ouvertes. N’invente pas de cause ou de responsable. Vérifie que le total vaut ouvertes + closes et que les retards ne dépassent pas les ouvertes.
4. Présente le brouillon pour relecture. Le registre et le modèle restent inchangés. Aucun message, aucune publication.
