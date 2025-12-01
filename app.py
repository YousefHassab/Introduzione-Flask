from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app) #abilita CORS per TUTTE le route


@app.route("/profilo")
def profilo():
    return jsonify({
    "nome": "simone",
    "professione": "giocatore professionista di clash royale",
    "status": "swag"
})
if __name__ == "__main__":
    app.run(debug=True, port=5000)