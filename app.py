from flask import Flask, request, jsonify
from db import Database

#Instanaciar flask
app = Flask(__name__)

#Crear la rutas 
@app.route("/clientes", methods=['GET'])
def listar_clientes():
    #Instanciar la clase 
    db = Database()
    data = db.execute("select * from cliente")
    db.close()
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
