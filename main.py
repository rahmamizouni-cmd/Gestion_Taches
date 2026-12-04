taches = []
def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()

    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches.append(titre)
        print("Tâche ajoutée avec succès.")
def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche disponible.")
    else:
        print("\n--- LISTE DES TÂCHES ---")

        for i in range(len(taches)):
            print(i + 1, "-", taches[i])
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
def rechercher_tache():
    mot_cle = input("Entrez un mot-clé : ").strip()
    if mot_cle == "":
        print("Erreur : le mot-clé ne peut pas être vide.")
        return
    if len(taches) == 0:
        print("Aucune tâche disponible.")
        return
    trouve = False
    for i in range(len(taches)):
        if mot_cle.lower() in taches[i].lower():
            print(i + 1, "-", taches[i])
            trouve = True

        else:
            print("Aucune tâche trouvée.")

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
while True:

    print("\n=== GESTION DES TÂCHES ===")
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
        print("Merci d'avoir utilisé notre application.")
        break

    else:
        print("Erreur : choix invalide.")

