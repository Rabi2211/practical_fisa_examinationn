from flask import Flask, request, jsonify
from database_methods import add_learner, show_all, update_learner, delete_learner
import sqlite3

def initialize_database():
  conn =sqlite3.connect("learners.db")


app = (__name__)
@app.route( "/learners",methods=["PUT"])
def add():
  add_learner() 
add()

@app.route("/learners", methods=["GET"])
def show():
  show_all()
show()

@app.route("/learners", methods=["PATCH"])
def update():
  update_learner()
update()
@app.route("/learners", methods=["DELETE"])
def delete():
  delete_learner()
delete()

if __name__ == "__main__":
  initialize_database()
  