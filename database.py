import sqlite3

def init_db():
    conn = sqlite3.connect('usuarios.db')
    cursor = conn.cursor()
    # La instrucción exacta de tu tarea:
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            email TEXT NOT NULL UNIQUE, 
            password TEXT NOT NULL, 
            role TEXT DEFAULT 'cliente'
        )
    ''')
    conn.commit()
    conn.close()
    print("Base de datos e inicializada con éxito.")

if __name__ == "__main__":
    init_db()