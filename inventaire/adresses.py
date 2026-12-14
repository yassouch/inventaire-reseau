"""Fonctions utilitaires sur les adresses IPv4."""

import ipaddress


def est_ip_valide(adresse):
    """Retourne True si la chaîne est une adresse IPv4 valide."""
    try:
        ipaddress.IPv4Address(adresse)
        return True
    except ValueError:
        return False
