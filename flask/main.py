from flask import Flask


app = Flask(__name__)

@app.route("/")
def home():
    return "ciao"

@app.route("/indovinello")
def indovinello():
    return "è una cosa che si elabora nel tempo può essere infinita ma può avere degli errori,che cos'è?"

app.run(debug=True)
ciao