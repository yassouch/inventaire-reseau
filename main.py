from inventaire.equipements import afficher, charger


def main():
    equipements = charger("equipements.json")
    afficher(equipements)


if __name__ == "__main__":
    main()