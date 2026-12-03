from createTable import conn, cur
from datetime import datetime, timedelta

def add_learner(name,programe,quiz_mark,learner_type,registered_on):
    formated = datetime.strptime(registered_on, "%D/%m/%Y").day()
    date_to_database = datetime.strftime(formated, "%Y-%m-%D")
    cur.execute("INSERT INTO Learners (name,programme,quiz_mark,learner_type,registered_on) VALUES (?,?,?,?,?)", (name,programe, quiz_mark, learner_type,date_to_database))
    conn.commit()
    add_learner(name,programe, quiz_mark, learner_type,date_to_database)
def show_all():
    cur.execute("SELECT * FROM learners")
    learners = cur.fetchall()
    for learner in learners:
        return learner
show_all()
            

def update_learner(quiz_mark,selected_id):
    cur.execute("UPDATE learners SET mark=? WHERE id=?", (quiz_mark,selected_id))
    conn.commit()
    update_learner(quiz_mark,selected_id)

def delete_learner(selected_id):
    cur.execute("DELETE FROM learner WHERE id=?", (selected_id,))
    conn.commit()
    delete_learner(selected_id)

