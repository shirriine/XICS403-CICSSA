def introduction():
    print("=" * 50)
    print("   BIENVENUE DANS FORT BOYARD SIMULATOR")
    print("=" * 50)
    print()
    print("Regles du jeu :")
    print("- Vous devez accomplir des epreuves pour gagner des cles")
    print("- L'objectif est de ramasser 3 cles pour acceder a la salle du tresor")
    print("- Une fois les 3 cles obtenues, vous devrez trouver le mot-code")
    print("- Bonne chance !")
    print()


def composer_equipe():
    equipe = []

    while True:
        nombre = input("Combien de joueurs dans l'equipe (1 a 3) ? ")
        if nombre in ["1", "2", "3"]:
            nombre = int(nombre)
            break
        else:
            print("Erreur : l'equipe doit avoir entre 1 et 3 joueurs.")

    leader_existe = False

    for i in range(nombre):
        print(f"\n--- Joueur {i + 1} ---")
        nom = input("Nom du joueur : ")
        profession = input("Profession : ")
        leader_input = input("Est-ce le leader de l'equipe ? (oui/non) : ")

        if leader_input.lower() == "oui":
            leader = True
            leader_existe = True
        else:
            leader = False

        joueur = {
            "nom": nom,
            "profession": profession,
            "leader": leader,
            "cles_gagnees": 0
        }
        equipe.append(joueur)

    if not leader_existe:
        equipe[0]["leader"] = True
        print(f"\nAucun leader designe. {equipe[0]['nom']} devient le leader.")

    print("\n--- Equipe constituee ---")
    for joueur in equipe:
        role = "Leader" if joueur["leader"] else "Membre"
        print(f"- {joueur['nom']} ({joueur['profession']}) - {role}")

    return equipe


def menu_epreuves():
    print("\n--- Menu des epreuves ---")
    print("1. Epreuve de Mathematiques")
    print("2. Epreuve de Logique")
    print("3. Epreuve du hasard")
    print("4. Enigme du Pere Fouras")

    while True:
        choix = input("Choix : ")
        if choix in ["1", "2", "3", "4"]:
            return int(choix)
        else:
            print("Choix invalide. Entrez un numero entre 1 et 4.")


def choisir_joueur(equipe):
    print("\n--- Choisir un joueur ---")
    for i in range(len(equipe)):
        joueur = equipe[i]
        role = "Leader" if joueur["leader"] else "Membre"
        print(f"{i + 1}. {joueur['nom']} ({joueur['profession']}) - {role}")

    while True:
        choix = input("Entrez le numero du joueur : ")
        try:
            index = int(choix) - 1
            if index >= 0 and index < len(equipe):
                return equipe[index]
            else:
                print("Numero invalide.")
        except:
            print("Entrez un numero valide.")


def enregistrer_historique(historique):
    with open('output/historique.txt', 'w', encoding='utf-8') as f:
        f.write("=== HISTORIQUE DE LA PARTIE ===\n\n")
        for entree in historique:
            f.write(f"Epreuve : {entree['epreuve']}\n")
            f.write(f"Joueur : {entree['joueur']}\n")
            f.write(f"Resultat : {entree['resultat']}\n")
            f.write("-" * 30 + "\n")
