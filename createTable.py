import sqlite3
conn = sqlite3.connect("learners.db")
cur = conn.cursor()




cur.execute("DROP TABLE IF EXISTS learners")
cur.execute("""
            CREATE TABLE learners(
                 id INTEGER PRIMARY KEY,
                 name TEXT NOT NULL,
                 programme TEXT NOT NULL,
                 quiz_mark INTEGER,
                 learner_type TEXT NOT NULL,
                 registered_on TEXT NOT NULL
            )
""")

conn.commit()
cur.execute("INSERT INTO learners (name,programme,quiz_mark,learner_type,registered_on) VALUES (?,?,?,?,?)",("rea","software",70,"funded", "2026-10-1"))
conn.commit()