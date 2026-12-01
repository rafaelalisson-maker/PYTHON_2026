import json

from dao_json.dao import DAO
from models.vacina import Vacina


class VacinaDAO(DAO):
    def abrir(self):
        try:
            with open("vacinas.json", "r", encoding="utf-8") as arquivo:
                lista = json.load(arquivo)
        except FileNotFoundError:
            self._objetos = []
            return

        self._objetos = [
            Vacina.from_json(dicionario)
            for dicionario in lista
        ]

    def salvar(self):
        with open("vacinas.json", "w", encoding="utf-8") as arquivo:
            json.dump(
                [obj.to_json() for obj in self._objetos],
                arquivo,
                ensure_ascii=False,
                indent=2,
            )
