import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
- Numero di Filiali presenti
- Numero di Collegamenti
- Lista di Collegamenti che superano l'importo indicato come soglia
        """
        raw_valore = (self._view.importo_medio_minimo.value or "").strip().replace(",", ".")
        if not raw_valore:
            self._view.show_alert("Inserisci un valore numerico per l'importo medio minimo (€).")
            return

        try:
            soglia = float(raw_valore)
        except ValueError:
            self._view.show_alert("Il valore inserito non è un numero valido.")
            return

        self._model.costruisci_grafo(soglia)

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Filiali presenti: {self._model.get_num_nodes()}")
        )
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Collegamenti: {self._model.get_num_edges()}")
        )

        for u, v, data in self._model.get_all_edges():
            peso = data.get("weight", 0.0)
            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"{u} -- {v} | Importo medio: {peso:.2f} €")
            )

        self._view.update()