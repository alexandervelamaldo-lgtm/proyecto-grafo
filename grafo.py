from collections import defaultdict, deque
import heapq

class Grafo:
    def __init__(self):
        self.adyacencia = defaultdict(list)

    def agregar_arista(self, ciudad1, ciudad2, distancia):
        self.adyacencia[ciudad1].append((ciudad2, distancia))
        self.adyacencia[ciudad2].append((ciudad1, distancia))  # grafo no dirigido

    def obtener_ciudades(self):
        return list(self.adyacencia.keys())

    # Algoritmo de Dijkstra CORREGIDO
    def dijkstra(self, inicio, destino):
        # Verificar si las ciudades existen
        if inicio not in self.adyacencia or destino not in self.adyacencia:
            return [], float('inf')
            
        dist = {nodo: float('inf') for nodo in self.adyacencia}
        dist[inicio] = 0
        prev = {}
        pq = [(0, inicio)]
        
        while pq:
            dist_actual, nodo_actual = heapq.heappop(pq)
            
            # Si encontramos una distancia mayor, saltar
            if dist_actual > dist[nodo_actual]:
                continue
                
            if nodo_actual == destino:
                break
                
            for vecino, peso in self.adyacencia[nodo_actual]:
                nueva_dist = dist_actual + peso
                if nueva_dist < dist[vecino]:
                    dist[vecino] = nueva_dist
                    prev[vecino] = nodo_actual
                    heapq.heappush(pq, (nueva_dist, vecino))

        # Reconstruir ruta si existe camino
        if dist[destino] == float('inf'):
            return [], float('inf')
            
        camino = []
        nodo = destino
        while nodo != inicio:
            camino.insert(0, nodo)
            nodo = prev.get(nodo, inicio)
        camino.insert(0, inicio)
        
        return camino, dist[destino]