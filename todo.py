tasks = []

while True:
    print("\n=== TODO LIST ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Quitter")
    # ajout ligne pour modification
    print("4. Supprimer une tâche")

    choix = input("Choix : ")

    if choix == "1":
        tache = input("Nouvelle tâche : ")
        tasks.append(tache)

    elif choix == "2":
        print("\nListe des tâches :")
        for i, t in enumerate(tasks, start=1):
            print(f"{i}. {t}")

    elif choix == "3":
        break