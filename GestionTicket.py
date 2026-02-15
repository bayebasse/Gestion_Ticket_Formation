
import mysql.connector
import bcrypt

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="techformation"
)

cursor = connection.cursor()

# INSCRIPTION
def signup():
    nom = input("Nom: ")
    email = input("Email: ")
    password = input("Mot de passe: ")

    hash_pwd=bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    hash_str=hash_pwd.decode('utf-8')

    try:
        sql = "INSERT INTO utilisateurs (nom, email, mot_de_passe) VALUES (%s,%s,%s)"
        cursor.execute(sql, (nom, email, hash_str))
        connection.commit()
        print("Compte créé avec succès ")
    except:
        print("Email déjà utilisé ")

# CONNEXION
def login():
    email = input("Email: ")
    password = input("Mot de passe: ")

    sql = "SELECT id, mot_de_passe, role FROM utilisateurs WHERE email=%s"
    cursor.execute(sql, (email,))
    user = cursor.fetchone()

    if user:
        user_id, hash_stocke, role = user

        if bcrypt.checkpw(password.encode('utf-8'), hash_stocke.encode('utf-8')):
            print("Connexion réussie ")
            dashboard(user_id, role)
        else:
            print("Mot de passe incorrect ")
    else:
        print("Email introuvable ")
        
    
        
# DASHBOARD
def dashboard(user_id, role):
    while True:
        print("1. Créer ticket")
        print("2. Voir mes tickets")
        if role == "admin":
            print("3. Voir tous les tickets")
        print("0. Déconnexion")

        choix = input("Choix: ")

        if choix == "1":
            create_ticket(user_id)
        elif choix == "2":
            view_my_tickets(user_id)
        elif choix == "3" and role == "admin":
            view_all_tickets()
        elif choix == "0":
            print("Déconnexion...")
            break
        else:
            print("Choix invalide")
            
# CREATION TICKET
def create_ticket(user_id):
    titre = input("Titre: ")
    description = input("Description: ")
    urgence = input("Urgence (Faible/Moyenne/Haute): ")

    sql = """INSERT INTO tickets (titre, description, urgence, utilisateur_id)
             VALUES (%s,%s,%s,%s)"""
    cursor.execute(sql, (titre, description, urgence, user_id))
    connection.commit()

    print("Ticket créé ")


#VOIR SES TICKETS

def view_my_tickets(user_id):
    sql = "SELECT id, titre, statut FROM tickets WHERE utilisateur_id=%s"
    cursor.execute(sql, (user_id,))
    tickets = cursor.fetchall()

    for t in tickets:
        print(f"ID:{t[0]} | {t[1]} | Statut: {t[2]}")

# ADMIN : VOIR TOUS
def view_all_tickets():
    sql = """SELECT tickets.id, titre, statut, utilisateurs.nom
             FROM tickets
             JOIN utilisateurs ON tickets.utilisateur_id = utilisateurs.id"""
    cursor.execute(sql)
    tickets = cursor.fetchall()

    for t in tickets:
        print(f"ID:{t[0]} | {t[1]} | {t[2]} | Auteur: {t[3]}")

while True:
    print("\n=== GESTION  TICKET===")
    print("1. Inscription")
    print("2. Connexion")
    print("0. Quitter")

    choix = input("Choix: ")

    if choix == "1":
        signup()
    elif choix == "2":
        login()
    elif choix == "0":
        print("Tu as quitté le Programme ")
        break
    else:
        print("Choix invalide")

