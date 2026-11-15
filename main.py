
# Application Python de gestion des tâches

# Liste qui contient toutes les tâches
taches = []


# Fonction pour ajouter une tâche
def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()

    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches.append(titre)
        print("Tâche ajoutée avec succès.")


# Fonction pour afficher les tâches
def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche disponible.")
    else:
        print("\n--- LISTE DES TÂCHES ---")

        for i in range(len(taches)):
            print(i + 1, "-", taches[i])


# Fonction pour rechercher une tâche
def rechercher_tache():
    mot_cle = input("Entrez un mot-clé : ").strip()

    trouve = False

    for i in range(len(taches)):
        if mot_cle.lower() in taches[i].lower():
            print(i + 1, "-", taches[i])
            trouve = True

        if trouve == False:
            print("Aucune tâche trouvée.")


# Programme principal
while True:

    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_tache()

    elif choix == "2":
        afficher_taches()

    elif choix == "3":
        rechercher_tache()

    elif choix == "0":
        print("Merci d'avoir utilisé notre application.")
        break

    else:
        print("Erreur : choix invalide.")
