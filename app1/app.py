import os
from pymongo import MongoClient
from dotenv import load_dotenv
from flask import Flask, request, render_template, redirect, url_for

load_dotenv()
app = Flask(__name__,template_folder="frontend")
client = MongoClient(os.getenv("MONGO_URI"))
db = client["hello"]#database name
xyz = db["byy"]#collection name

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit",methods=["POST"])
def submit():
    name = request.form["name"]
    gmail = request.form["gmail"]

    data ={
    "name":name,
    "gmail":gmail
    }
    xyz.insert_one(data)
    return redirect(url_for("result"))

@app.route("/result")
def result():
    xyz_data = list(xyz.find({},{"_id":0}))
    return render_template("result.html",xyz=xyz_data)



@app.route("/edit/<id>")
def edit(id):
    contacts_data = contact.find_one({"_id":ObjectId(id)})
    return render_template("edit.html",contact=contacts_data)

@app.route("/update/<id>",methods=["POST"])
def update(id):
    name = request.form["name"]
    gmail = request.form["gmail"]
    
    contact.update_one(
        {"_id":ObjectId(id)},
        {"$set":{
            "name":name,
            "gmail":gmail
        }}
    )
    return redirect(url_for("result"))

@app.route("/delete/<id>",methods=["POST"])
def delete(id):
    contact.delete_one({"_id":ObjectId(id)})
    return redirect(url_for("result"))

if __name__ == "__main__":
    client.admin.command("ping")
    print("api running on port: 5000")
    app.run(host="127.0.0.1",port=5000,debug=True)