"""Chargement et affichage de l'inventaire des équipements."""

import json
from inventaire.adresses import est_ip_valide


def charger(chemin):
    """Lit le fichier JSON et retourne la liste des équipements."""
    with open(chemin, encoding="utf-8") as fichier:
        return json.load(fichier)


def afficher(equipements):
    """Affiche chaque équipement avec l'état de son adresse IP."""
    for eq in equipements:
        etat = "OK" if est_ip_valide(eq["ip"]) else "IP INVALIDE"
        print(f"{eq['nom']:<10} {eq['type']:<10} {eq['ip']:<16} {etat}")
