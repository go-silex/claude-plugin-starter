"""Compte les actions sans envoyer les lignes de l'export au modèle."""

import argparse
import csv
from datetime import date
from pathlib import Path


def jour(texte):
    valeur = date.fromisoformat(texte)
    if valeur.isoformat() != texte:
        raise ValueError("date attendue : AAAA-MM-JJ")
    return valeur


def bilan(fichier, reference):
    lignes = csv.DictReader(fichier, strict=True)
    champs = lignes.fieldnames or []
    if not {"id", "echeance", "statut"}.issubset(champs) or len(champs) != len(set(champs)):
        raise ValueError("en-têtes uniques requis, dont id,echeance,statut")

    vus = set()
    ouvertes = retards = 0
    for ligne in lignes:
        numero = lignes.line_num
        if None in ligne or None in ligne.values():
            raise ValueError(f"ligne {numero} : nombre de colonnes incorrect")
        identifiant = ligne["id"].strip()
        if not identifiant or identifiant in vus:
            raise ValueError(f"ligne {numero} : identifiant vide ou en double")
        vus.add(identifiant)
        try:
            echeance = jour(ligne["echeance"])
        except ValueError:
            raise ValueError(f"ligne {numero} : échéance invalide (AAAA-MM-JJ)") from None
        if ligne["statut"] == "ouverte":
            ouvertes += 1
            if echeance < reference:
                retards += 1
        elif ligne["statut"] != "close":
            raise ValueError(f"ligne {numero} : statut attendu ouverte ou close")

    return (
        f"{reference} | total : {len(vus)} | ouvertes : {ouvertes} | "
        f"en retard : {retards} | closes : {len(vus) - ouvertes}"
    )


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("export", type=Path)
    cli.add_argument("date", type=jour, metavar="AAAA-MM-JJ")
    args = cli.parse_args()
    try:
        with args.export.open(encoding="utf-8-sig", newline="") as fichier:
            print(bilan(fichier, args.date))
    except (OSError, ValueError, csv.Error) as erreur:
        cli.error(str(erreur))
