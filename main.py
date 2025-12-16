from models import Produit, Client
import sqlite_dao
import mysql_dao
import sys

def afficher_menu():
    print("\n--- MENU GESTION BOUTIQUE ---")
    print("1. Ajouter un produit")
    print("2. Lister les produits")
    print("3. Modifier prix d'un produit")
    print("4. Ajouter un client")
    print("5. Lister les clients")
    print("6. Rechercher client par email")
    print("0. Quitter")

def main():
    print("Choisissez votre base de données :")
    print("1. SQLite (Fichier local)")
    print("2. MySQL (Serveur distant)")
    choix_db = input("Votre choix (1 ou 2) : ")

    # Sélection du driver (Pattern Strategy ou Injection de dépendance simplifiée)
    if choix_db == "1":
        dao = sqlite_dao
        print(">> Mode SQLite activé.")
    elif choix_db == "2":
        dao = mysql_dao
        print(">> Mode MySQL activé.")
    else:
        print("Choix invalide.")
        sys.exit()

    # Initialisation des tables
    dao.initialiser_db()

    while True:
        afficher_menu()
        choix = input("Choix : ")

        if choix == "1":
            nom = input("Nom du produit : ")
            prix = float(input("Prix : "))
            p = Produit(nom, prix)
            dao.ajouter_produit(p)

        elif choix == "2":
            produits = dao.lister_produits()
            print("\n--- Liste des produits ---")
            for p in produits:
                print(p)

        elif choix == "3":
            id_prod = int(input("ID du produit à modifier : "))
            new_price = float(input("Nouveau prix : "))
            dao.modifier_prix_produit(id_prod, new_price)

        elif choix == "4":
            nom = input("Nom du client : ")
            email = input("Email : ")
            c = Client(nom, email)
            dao.ajouter_client(c)

        elif choix == "5":
            clients = dao.lister_clients()
            print("\n--- Liste des clients ---")
            for c in clients:
                print(c)

        elif choix == "6":
            email = input("Email à rechercher : ")
            client = dao.rechercher_client_par_email(email)
            if client:
                print(f"Trouvé : {client}")
            else:
                print("Aucun client trouvé avec cet email.")

        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Commande inconnue.")

if __name__ == "__main__":
    main()