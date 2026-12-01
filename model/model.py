from database.dao import DAO
import networkx as nx


class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        self.G.clear()

        filiali_map = DAO.get_all_filiali()
        self._nodes = list(filiali_map.values())
        self.G.add_nodes_from(self._nodes)

        collegamenti = DAO.get_collegamenti(filiali_map)
        self._edges = []

        for f1, f2, valore in collegamenti:
            if valore >= threshold:
                self.G.add_edge(f1, f2, weight=valore)
                self._edges.append((f1, f2, valore))

        self._edges.sort(key=lambda item: item[2], reverse=True)

    def get_num_edges(self):
        return self.G.number_of_edges()

    def get_num_nodes(self):
        return self.G.number_of_nodes()

    def get_all_edges(self):
        return self.G.edges(data=True)