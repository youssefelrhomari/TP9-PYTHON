import sqlite3
from models import Produit, Client

DB_NAME = "boutique.db"

def get_connection():
    try:
        conn = sqlite3.connect(DB_NAME)
        return conn
    except sqlite3.Error as e:
        print(f"Erreur connexion SQLite: {e}")
        return None

def initialiser_db():
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS produits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                prix REAL NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        """)
        conn.commit()
        conn.close()
        print("Base SQLite initialisée.")

# --- Opérations CRUD ---

def ajouter_produit(produit):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO produits (nom, prix) VALUES (?, ?)", (produit.nom, produit.prix))
        conn.commit()
        print("Produit ajouté (SQLite).")
    except sqlite3.Error as e:
        print(f"Erreur ajout produit: {e}")
    finally:
        conn.close()

def ajouter_client(client):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO clients (nom, email) VALUES (?, ?)", (client.nom, client.email))
        conn.commit()
        print("Client ajouté (SQLite).")
    except sqlite3.IntegrityError:
        print("Erreur: Cet email existe déjà.")
    finally:
        conn.close()

def lister_produits():
    conn = get_connection()
    produits = []
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM produits")
    for row in cursor.fetchall():
        produits.append(Produit(row[1], row[2], row[0]))
    conn.close()
    return produits

def lister_clients():
    conn = get_connection()
    clients = []
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clients")
    for row in cursor.fetchall():
        clients.append(Client(row[1], row[2], row[0]))
    conn.close()
    return clients

def rechercher_client_par_email(email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clients WHERE email = ?", (email,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return Client(row[1], row[2], row[0])
    return None

def modifier_prix_produit(id_produit, nouveau_prix):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE produits SET prix = ? WHERE id = ?", (nouveau_prix, id_produit))
    conn.commit()
    conn.close()
    print("Prix mis à jour (SQLite).")