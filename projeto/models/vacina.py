import math


class Vacina:
    def __init__(self, id, nome, preco):
        self.set_id(id)
        self.set_nome(nome)
        self.set_preco(preco)

    def set_id(self, id):
        if id < 0:
            raise ValueError("Id não pode ser negativo")
        self.__id = id

    def set_nome(self, nome):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("Nome da vacina deve ser informado")
        self.__nome = nome.strip()

    def set_preco(self, preco):
        if (
            isinstance(preco, bool)
            or not isinstance(preco, (int, float))
            or not math.isfinite(preco)
            or preco < 0
        ):
            raise ValueError("Preço deve ser um número não negativo")
        self.__preco = preco

    def get_id(self):
        return self.__id

    def get_nome(self):
        return self.__nome

    def get_preco(self):
        return self.__preco

    def __str__(self):
        return f"{self.__id} - {self.__nome} - {self.__preco:.2f}"

    def to_json(self):
        return {"id": self.__id, "nome": self.__nome, "preco": self.__preco}

    @staticmethod
    def from_json(dic):
        return Vacina(dic["id"], dic["nome"], dic["preco"])
