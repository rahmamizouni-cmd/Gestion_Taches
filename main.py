taches = []


def ajouter_tache():
    t = input("Titre de la tâche : ")

    if t.strip() == "":
        print("Le titre ne peut pas être vide.")
    else:
        taches.append({"titre": t, "terminee": False})
        print("Tâche ajoutée avec succès !")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche enregistrée.")
    else:
        print("\n=== LISTE DES TACHES ===")
        for i, t in enumerate(taches, start=1):
            etat = "Terminée" if t["terminee"] else "À faire"
            print(i, "-", t["titre"], "-", etat)


def rechercher_tache():
    mot = input("Mot-clé à rechercher : ")
    trouve = False

    for i, t in enumerate(taches, start=1):
        if mot.lower() in t["titre"].lower():
            etat = "Terminée" if t["terminee"] else "À faire"
            print(i, "-", t["titre"], "-", etat)
            trouve = True

    if not trouve:
        print("Aucune tâche trouvée.")


def modifier_tache():
    afficher_taches()

    if len(taches) == 0:
        return

    try:
        numero = int(input("Numéro de la tâche à modifier : "))

        if numero < 1 or numero > len(taches):
            print("Numéro de tâche inexistant.")
            return

        nouveau_titre = input("Nouveau titre : ")

        if nouveau_titre.strip() == "":
            print("Le titre ne peut pas être vide.")
            return

        taches[numero - 1]["titre"] = nouveau_titre
        print("Tâche modifiée avec succès !")

    except ValueError:
        print("Veuillez saisir un numéro valide.")


def supprimer_tache():
    afficher_taches()

    if len(taches) == 0:
        return

    try:
        numero = int(input("Numéro de la tâche à supprimer : "))

        if numero < 1 or numero > len(taches):
            print("Numéro de tâche inexistant.")
            return

        confirmation = input("Confirmer la suppression ? (o/n) ")

        if confirmation.lower() == "o":
            taches.pop(numero - 1)
            print("Tâche supprimée avec succès.")
        else:
            print("Suppression annulée.")

    except ValueError:
        print("Veuillez saisir un numéro valide.")


def terminer_tache():
    afficher_taches()

    if len(taches) == 0:
        return

    try:
        numero = int(input("Numéro de la tâche à terminer : "))

        if numero < 1 or numero > len(taches):
            print("Numéro de tâche inexistant.")
            return

        taches[numero - 1]["terminee"] = True
        print("Tâche marquée comme terminée !")

    except ValueError:
        print("Veuillez saisir un numéro valide.")


while True:
    print("\n===== GESTION DES TACHES V2 =====")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer comme terminée")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_tache()

    elif choix == "2":
        afficher_taches()

    elif choix == "3":
        rechercher_tache()

    elif choix == "4":
        modifier_tache()

    elif choix == "5":
        supprimer_tache()

    elif choix == "6":
        terminer_tache()

    elif choix == "0":
        print("Au revoir !")
        break

    else:
        print("Choix invalide.")
ajouter_tache()
afficher_taches()
