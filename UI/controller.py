from UI.alert import AlertManager
from model.model import Model
from UI.view import View
import flet as ft

class Controller:
    def __init__(self, view : View, model : Model):
        self._alert_manager = AlertManager(view._page)
        self._view = view
        self._model = model

    def handler_crea_grafo(self, e):
        valore = self._view._txt_nBus.value
        try:
            valore = int(valore)
            if valore > 0:
                self._model.crea_grafo(valore)
                self._view._lst_result.controls.clear()
                self._view._lst_result.controls.append(ft.Text(f"Grafo creato correttamente. Nodi: {self._model.conta_nodi(self._model._graph)}, Archi: {self._model.conta_edges(self._model._graph)}"))
                self._view._btnUtentiConnessi.disabled = False
                self._view._ddUtente.disabled = False
                self._view._txtL.disabled = False
                self._view._btnSequenza.disabled = False
                self._model.popola_ddUtente()
                self.aggiungi_dropdown()
                self._view._page.update()


            else:
                self._alert_manager.show_alert("Il valore deve essere un intero positivo!")


        except ValueError:
            self._alert_manager.show_alert("Il valore deve essere un numero!")
            return




    def handler_utenti_connessi(self, e):
        utenti = self._model.utenti_piu_connessi(self._model._graph)
        users = self._model.load_all_users()
        self._view._lst_result.controls.clear()
        for utente, peso in utenti.items():
            for user in users:
                if utente == user.user_id:
                    nome = user.name
                    self._view._lst_result.controls.append(ft.Text(f"{nome} ({utente}) - strenght = {peso}"))
        self._view._page.update()




    def aggiungi_dropdown(self):
        utenti = self._model.popola_ddUtente()
        opzioni = []
        for user_id, nome in utenti:
            opzioni.append(ft.dropdown.Option(key=str(user_id), text=f"{nome} ({user_id})"))
        self._view._ddUtente.options = opzioni
        self._view._page.update()


    def percorso(self, e):
        inizio =  self._view._ddUtente.value
        lunghezza = self._view._txtL.value
        try:
            lunghezza = int(lunghezza)
            if lunghezza > 1 and lunghezza <= (self._model.conta_nodi(self._model._graph)):
                percorso, costo = self._model.calcola_percorso(inizio, lunghezza)
                self._view._lst_result.controls.clear()
                self._view._lst_result.controls.append(ft.Text(f"Punteggio totale = {costo}"))
                self._view._lst_result.controls.append(ft.Text(f"Sequenza trovata:"))
                users = self._model.load_all_users()
                for p in percorso:
                    for user in users:
                        if p == user.user_id:
                            nome = user.name
                            self._view._lst_result.controls.append(ft.Text(f"{nome} ({p})"))
                self._view.update_page()
            else:
                self._view.show_alert("Inserire un numero valido (>2 e <= dei nodi del grafo)!")

        except ValueError:
            self._view.show_alert("Inserire un numero!")





