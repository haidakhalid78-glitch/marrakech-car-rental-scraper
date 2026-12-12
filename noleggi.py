"""Generate an illustrative car-rental comparison report.

This script does NOT scrape live websites. The records below are sample data
and must never be presented as current market prices or live availability.
"""
import os
from datetime import datetime, timezone

SAMPLE_DATA = [
    {"Modèle": "Peugeot 301", "Carburant": "Essence", "Prix_MAD": 300, "Zone": "Aéroport"},
    {"Modèle": "Citroën C-Elysée", "Carburant": "Diesel", "Prix_MAD": 350, "Zone": "Guéliz"},
    {"Modèle": "Fiat Doblò", "Carburant": "Diesel", "Prix_MAD": 450, "Zone": "Aéroport"},
]

def main():
    os.makedirs("reports", exist_ok=True)
    now = datetime.now(timezone.utc)
    filename = f"reports/exemple_location_marrakech_{now:%Y-%m-%d}.md"

    lines = [
        "# Comparaison illustrative — location de voiture à Marrakech",
        "",
        f"Date de génération : {now:%Y-%m-%d %H:%M UTC}",
        "",
        "> **DONNÉES DE DÉMONSTRATION NON VÉRIFIÉES.** Ce script ne collecte aucune annonce en direct.",
        "> Les prix ci-dessous sont des valeurs d'exemple issues du code et ne constituent pas des offres.",
        "",
        "| Modèle | Carburant | Prix d'exemple (MAD/jour) | Zone indicative |",
        "|---|---|---:|---|",
    ]
    for car in SAMPLE_DATA:
        lines.append(
            f"| {car['Modèle']} | {car['Carburant']} | {car['Prix_MAD']} | {car['Zone']} |"
        )
    lines += [
        "",
        "## Avant toute réservation",
        "- Confirmer le tarif actuel, la disponibilité et la durée minimale auprès du loueur.",
        "- Vérifier assurance, caution, kilométrage, carburant et frais aéroport.",
        "- Lire le contrat et photographier l'état du véhicule au départ.",
        "",
        "## Pour transformer ce prototype en comparateur réel",
        "Ajouter des sources autorisées, vérifier leurs conditions d'utilisation et robots.txt,",
        "enregistrer l'URL et la date de chaque offre, puis contrôler manuellement les prix.",
    ]
    with open(filename, "w", encoding="utf-8") as report:
        report.write("\n".join(lines) + "\n")
    print(f"Exemple de rapport créé : {filename}")

if __name__ == "__main__":
    main()
