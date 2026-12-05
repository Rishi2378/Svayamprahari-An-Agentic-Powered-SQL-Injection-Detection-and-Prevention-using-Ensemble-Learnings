import os
import random
import pymysql
from dotenv import load_dotenv

load_dotenv()

MYSQL_HOST = os.getenv("MYSQL_HOST", "127.0.0.1")
MYSQL_PORT = int(os.getenv("MYSQL_PORT", 3306))
MYSQL_USER = os.getenv("MYSQL_USER", "root")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "root")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "vulnerable_login_db")

def get_connection(use_database=True):
    return pymysql.connect(
        host=MYSQL_HOST,
        port=MYSQL_PORT,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DATABASE if use_database else None,
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True
    )

def generate_100_users():
    """Generates 100 realistic member profiles with details."""
    first_names = [
        "Aarav", "Aditi", "Rohan", "Ananya", "Vikram", "Pooja", "Rahul", "Sneha", "Karan", "Priya",
        "Alexander", "Emily", "Michael", "Sophia", "Daniel", "Emma", "James", "Olivia", "William", "Ava",
        "David", "Isabella", "Joseph", "Mia", "Charles", "Charlotte", "Thomas", "Amelia", "Christopher", "Harper",
        "Suresh", "Kavita", "Arjun", "Divya", "Manish", "Meera", "Siddharth", "Neha", "Nikhil", "Shreya",
        "Ethan", "Liam", "Noah", "Lucas", "Benjamin", "Henry", "Mason", "Sebastian", "Jack", "Owen",
        "Aaliyah", "Chloe", "Penelope", "Layla", "Riley", "Zoey", "Nora", "Lily", "Eleanor", "Hannah"
    ]
    last_names = [
        "Sharma", "Verma", "Patel", "Reddy", "Mehta", "Iyer", "Nair", "Gupta", "Singh", "Kumar",
        "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
        "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
        "Joshi", "Bose", "Chawla", "Deshmukh", "Kulkarni", "Chopra", "Saxena", "Bhatia", "Malhotra", "Pandey"
    ]
    departments = ["Engineering", "Cybersecurity", "Finance", "Human Resources", "Sales", "Operations", "Research", "Legal", "Marketing", "IT Support"]
    roles = ["Software Engineer", "Security Analyst", "System Admin", "DevOps Engineer", "Product Manager", "Database Admin", "Network Engineer", "Financial Analyst", "QA Specialist", "Threat Hunter"]
    cities = ["New York", "San Francisco", "London", "Bengaluru", "Berlin", "Toronto", "Sydney", "Mumbai", "Singapore", "Tokyo"]

    # Base VIP users
    users = [
        (
            "admin",
            "SuperSecretPass2026!",
            "admin@corp-secure.internal",
            "System Administrator",
            "Infrastructure Security",
            "Senior Executive Admin",
            "+1-555-0100",
            "Austin",
            125000.00
        ),
        (
            "rishi",
            "RishiSecure#926",
            "rishi.lead@corp-secure.internal",
            "Rishi Kumar",
            "Cybersecurity",
            "Lead Security Architect",
            "+1-555-0101",
            "Bengaluru",
            135000.00
        )
    ]

    random.seed(42)  # Deterministic seed for repeatable test data
    used_usernames = {"admin", "rishi"}

    for i in range(1, 101):
        fn = random.choice(first_names)
        ln = random.choice(last_names)
        base_username = f"{fn.lower()}.{ln.lower()}"
        username = base_username
        suffix = 1
        while username in used_usernames:
            username = f"{base_username}{suffix}"
            suffix += 1
        used_usernames.add(username)

        full_name = f"{fn} {ln}"
        email = f"{username}@corp-secure.internal"
        pwd_patterns = [
            f"{fn}@{random.randint(100, 999)}!",
            f"Pass#{random.randint(1000, 9999)}",
            f"Welcome{random.randint(2023, 2026)}*",
            f"{ln.lower()}12345"
        ]
        password = random.choice(pwd_patterns)
        department = random.choice(departments)
        role = random.choice(roles)
        phone = f"+1-555-{random.randint(1000, 9999)}"
        city = random.choice(cities)
        salary = round(random.uniform(55000.0, 145000.0), 2)

        users.append((username, password, email, full_name, department, role, phone, city, salary))

    return users

def init_db(force_reseed=False):
    print(f"[*] Connecting to MySQL server ({MYSQL_HOST}:{MYSQL_PORT})...")
    conn = get_connection(use_database=False)
    try:
        with conn.cursor() as cursor:
            # 1. Create database
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{MYSQL_DATABASE}`;")
            cursor.execute(f"USE `{MYSQL_DATABASE}`;")

            # 2. Check table or recreate if force_reseed
            if force_reseed:
                print("[*] Recreating users table for fresh seed...")
                cursor.execute("DROP TABLE IF EXISTS users;")

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) NOT NULL UNIQUE,
                password VARCHAR(100) NOT NULL,
                email VARCHAR(100) NOT NULL,
                full_name VARCHAR(100),
                department VARCHAR(60),
                role VARCHAR(60),
                phone VARCHAR(30),
                city VARCHAR(50),
                salary DECIMAL(10, 2),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """)

            cursor.execute("SELECT COUNT(*) AS cnt FROM users;")
            row_count = cursor.fetchone()['cnt']

            if row_count < 100:
                print(f"[*] Seeding 100+ member records...")
                users_data = generate_100_users()
                cursor.executemany("""
                    INSERT IGNORE INTO users 
                    (username, password, email, full_name, department, role, phone, city, salary)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, users_data)

                cursor.execute("SELECT COUNT(*) AS cnt FROM users;")
                total = cursor.fetchone()['cnt']
                print(f"[+] Successfully seeded {total} members into `{MYSQL_DATABASE}`.users table!")
            else:
                print(f"[+] Database already populated with {row_count} members.")

        print(f"[+] MySQL Database `{MYSQL_DATABASE}` is ready and connected.")
    finally:
        conn.close()

if __name__ == '__main__':
    import sys
    force = '--force' in sys.argv
    init_db(force_reseed=force)
