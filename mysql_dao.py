import mysql.connector
from models import Produit, Client

# CONFIGURATION MYSQL
db_config = {
    'host': 'localhost',
    'user': 'root',      
    'password': '2005youssef',      
    'database': 'boutique'
}

def get_connection():
    try:
        conn = mysql.connector.connect(**db_config)
        return conn
    except mysql.connector.Error as e:
        print(f"Erreur connexion MySQL: {e}")
        return None

def initialiser_db():
    # On tente de créer les tables, supposant que la BDD 'boutique' existe déjà
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS produits (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(255) NOT NULL,
                prix DECIMAL(10, 2) NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(255) NOT NULL,
                email VARCHAR(255) UNIQUE NOT NULL
            )
        """)
        conn.commit()
        conn.close()
        print("Tables MySQL vérifiées/créées.")

# --- Opérations CRUD ---

def ajouter_produit(produit):
    conn = get_connection()
    if not conn: return
    try:
        cursor = conn.cursor()
        
        cursor.execute("INSERT INTO produits (nom, prix) VALUES (%s, %s)", (produit.nom, produit.prix))
        conn.commit()
        print("Produit ajouté (MySQL).")
    except mysql.connector.Error as e:
        print(f"Erreur ajout: {e}")
    finally:
        conn.close()

def ajouter_client(client):
    conn = get_connection()
    if not conn: return
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO clients (nom, email) VALUES (%s, %s)", (client.nom, client.email))
        conn.commit()
        print("Client ajouté (MySQL).")
    except mysql.connector.Error as e:
        print(f"Erreur ajout client: {e}")
    finally:
        conn.close()

def lister_produits():
    conn = get_connection()
    if not conn: return []
    produits = []
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM produits")
    for row in cursor.fetchall():
        produits.append(Produit(row[1], row[2], row[0]))
    conn.close()
    return produits

def lister_clients():
    conn = get_connection()
    if not conn: return []
    clients = []
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clients")
    for row in cursor.fetchall():
        clients.append(Client(row[1], row[2], row[0]))
    conn.close()
    return clients

def rechercher_client_par_email(email):
    conn = get_connection()
    if not conn: return None
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clients WHERE email = %s", (email,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return Client(row[1], row[2], row[0])
    return None

def modifier_prix_produit(id_produit, nouveau_prix):
    conn = get_connection()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("UPDATE produits SET prix = %s WHERE id = %s", (nouveau_prix, id_produit))
    conn.commit()
    conn.close()
    print("Prix mis à jour (MySQL).")