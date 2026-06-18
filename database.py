import sqlite3

def create_tables():

    conn = sqlite3.connect(
        "database.db"
    )

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS scores(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_email TEXT,
        topic TEXT,
        score INTEGER
    )
    """)

    conn.commit()

    conn.close()

def save_score( user_email,topic, score):

    import sqlite3

    conn = sqlite3.connect(
        "database.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO scores
        (user_email,topic,score)
        VALUES(?,?,?)
        """,
        (
            user_email,
            topic,
            score
        )
    )

    conn.commit()

    conn.close()

def get_scores(user_email):

    import sqlite3

    conn = sqlite3.connect(
        "database.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM scores
        WHERE user_email=?
        """,
        (user_email,)
    )

    data = cursor.fetchall()

    conn.close()

    return data    