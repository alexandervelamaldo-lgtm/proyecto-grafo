from flask import Flask, render_template, request
from grafo import Grafo

app = Flask(__name__)

# Crear el grafo
mapa = Grafo()
mapa.agregar_arista("Santa Cruz", "Montero", 50)
mapa.agregar_arista("Santa Cruz", "Cotoca", 25)
mapa.agregar_arista("Montero", "Warnes", 20)
mapa.agregar_arista("Warnes", "Cotoca", 40)
mapa.agregar_arista("Montero", "Buena Vista", 35)
mapa.agregar_arista("Cotoca", "San José", 80)

@app.route('/')
def index():
    ciudades = mapa.obtener_ciudades()
    return render_template('index.html', ciudades=ciudades)

@app.route('/ruta', methods=['POST'])
def ruta():
    origen = request.form['origen']
    destino = request.form['destino']

    camino, distancia = mapa.dijkstra(origen, destino)
    return render_template('resultado.html',
                           origen=origen,
                           destino=destino,
                           camino=camino,
                           distancia=distancia)

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
