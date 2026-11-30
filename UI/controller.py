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
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # Leggo il testo inserito nel TextField della soglia
        valore = self._view.importo_medio_minimo.value

        # Verifico che il valore sia convertibile in numero, evitando campi vuoti o stringe
        try:
            valore=float(valore)
        except ValueError:
            self._view.show_alert("Inserire un valore numerico")
            return

        # Costruisco il grafo applicando la soglia scelta
        self._model.costruisci_grafo(valore)

        # Numero totale di nodi (filiali) e archi (collegamenti)
        nodi=self._model.get_num_nodes()
        collegamenti=self._model.get_num_edges()

        # Svuoto la ListView prima di inserire i nuovi risultati
        self._view.lista_visualizzazione.controls.clear()

        # Aggiungo alla View il num totale di nodi e collegamenti
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Filiali: {nodi}\nNumero di collegamenti {collegamenti}"))

        # Aggiungo una riga di testo alla View per ciascun collegamento presente nel grafo
        for arco in self._model.get_all_edges():
            arco_in_testo=ft.Text(arco)
            self._view.lista_visualizzazione.controls.append(arco_in_testo)

        self._view.update()