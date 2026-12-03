from tkinter import Tk, ttk
import tkinter as tk
import tkinter as Treeview
from flask import request
from tkinter import Label
BASE_URL = "htt://127.0.0.1:5000"
from database_methods import add_learner, show_all, update_learner, delete_learner

def selection(table):
    selected_id = table.selection("id")
    selection(table)

def call_api(method,path,**options):
    call = request(method=["GET"], path=BASE_URL, timeout=10, **options)
    call_api(method,path)

def clean_inputs(name,programme,quiz_mark,learner_type,registered_on):
    name.delete(0,tk.END)
    programme.delete(0, tk.END)
    quiz_mark.delete(0, tk.END)
    learner_type.delete(0, tk.END)
    registered_on.delete(0, tk.END)
    clean_inputs(name,programme,quiz_mark,learner_type,registered_on)

window = tk.Tk()
window.geometry("450x250")


input_frame = tk.Frame(window)
input_frame.pack()
name_input = tk.Entry(input_frame)
name = name_input.get().strip().title()

programme_input = tk.Entry(input_frame)
programme = programme_input.get().strip().title()

quiz_mark_input = tk.Entry(input_frame)
quiz_mark = quiz_mark_input.get().strip()

learner_type_input = tk.Entry(input_frame)
learner_type = learner_type_input.get().strip().title()

registered_on_input = tk.Entry(input_frame, text="fill in with format: %D/%m/%Y")
registered_on = registered_on_input.get().strip()


button_frame = tk.Frame(window)
tk.Button(button_frame, text="add learner to database", command= add_learner(name,programme, quiz_mark,learner_type,registered_on))
tk.Button(button_frame, text="show all learners", command= show_all())
tk.Button(button_frame, text="update learner marks", command=update_learner())
tk.Button(button_frame,text="delete learner", command=delete_learner())


table_frame = tk.Frame(window)
table_frame.pack()
table = ttk.Treeview(
    window,
    columns= ("id","name","programme","quiz_mark","learner_type","registered_on"),
    row = "headings",
    height=8
)

table.heading("id", text="ID", padx=4)
table.heading("name", text="Name", padx=4)
table.heading("programme", text="Programme", padx=4)
table.heading("quiz_mark", text="Quiz Mark", padx=4)
table.heading("learner_type", text="Learner Type", padx =4)
table.heading("registered_on", text="Registered On", padx=4)
table.column("id",width=50)
table.column("name", width=160)
table.column("programme", width=160)
table.column("quiz_mark", width=160)
table.column("learner_type", width=160)
table.column("registered_on", width=160)
table.pack()
window.mainloop()