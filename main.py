from task_manager import TaskManager


def afficher_menu():
    print("\n=== GESTIONNAIRE DE TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Marquer une tâche comme terminée")
    print("4. Supprimer une tâche")
    print("5. Quitter")


def main():
    gestionnaire = TaskManager()
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            titre = input("Titre de la tâche : ").strip()
            if titre:
                tache = gestionnaire.ajouter(titre)
                print(f"Tâche ajoutée (n° {tache['id']}).")
            else:
                print("Le titre ne peut pas être vide.")
        elif choix == "2":
            taches = gestionnaire.lister()
            if not taches:
                print("Aucune tâche enregistrée.")
            for tache in taches:
                statut = "Terminée" if tache["terminee"] else "À faire"
                print(f"{tache['id']}. [{statut}] {tache['titre']}")
        elif choix == "3":
            try:
                identifiant = int(input("Numéro de la tâche : "))
                if gestionnaire.terminer(identifiant):
                    print("Tâche marquée comme terminée.")
                else:
                    print("Tâche introuvable.")
            except ValueError:
                print("Veuillez saisir un numéro valide.")
        elif choix == "4":
            try:
                identifiant = int(input("Numéro de la tâche : "))
                if gestionnaire.supprimer(identifiant):
                    print("Tâche supprimée.")
                else:
                    print("Tâche introuvable.")
            except ValueError:
                print("Veuillez saisir un numéro valide.")
        elif choix == "5":
            print("À bientôt !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
