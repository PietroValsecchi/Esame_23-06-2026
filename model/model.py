from networkx.classes import graph

from database.dao import Dao
import networkx as nx

from model.user import User


class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._users_list = []
        self.load_all_users()

    def load_all_users(self):
        self._users_list = Dao.read_all_users()
        return self._users_list


    def crea_grafo(self, valore):
        self._graph.clear()
        utenti = Dao.get_utente(valore).values()
        for utente in utenti:
            self._graph.add_node(utente.user_id)
        nodi = list(self._graph.nodes())
        for nodo in nodi:
            connessi = Dao.get_user_connessi(nodo)
            if connessi:
                for arrivo, peso in connessi.items():
                    if arrivo in nodi:
                        self._graph.add_edge(nodo, arrivo, weight=peso)

        return self._graph

    def conta_nodi(self, graph):
        n = 0
        for nodo in list(graph.nodes()):
            n+=1
        return n

    def conta_edges(self, graph):
        n = 0
        for edge in list(graph.edges()):
            n+=1
        return n

    def utenti_piu_connessi(self, graph):
        nodi = list(graph.nodes())
        risultato = {}
        for nodo in nodi:
            peso = 0
            for e in list(graph.edges(nodo, data=True)):
                peso += e[2]['weight']
            risultato[nodo] = peso
        risultato = dict(sorted(risultato.items(),key=lambda x: x[1], reverse=True))
        return risultato

    def popola_ddUtente(self):
        nodi = list(self._graph.nodes())
        users = self.load_all_users()
        risultato = []

        for nodo in nodi:
            for user in users:
                if nodo == user.user_id:
                    risultato.append((user.user_id, user.name))

        return risultato

    def calcola_percorso(self, inizio, lunghezza):
        self.percorso = [inizio]
        self.costo = 0
        soglia = lunghezza
        self.ricorsione(self.percorso, soglia, self.costo)
        return self.percorso, self.costo

    def ricorsione(self, percorso, soglia, costo):
        if len(percorso) == soglia:
            if costo > self.costo:
                self.costo = costo
                self.percorso = percorso.copy()
        else:
            vicini = self._graph.neighbors(percorso[-1])
            for v in vicini:
                if v not in percorso:
                    nuovo_costo = costo + self._graph[percorso[-1]][v]["weight"]
                    percorso.append(v)
                    self.ricorsione(self.percorso, soglia, nuovo_costo)
                    percorso.pop()










