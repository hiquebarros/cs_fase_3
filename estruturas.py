"""Estruturas de dados: tabela hash."""


class HashTable:
    """Tabela hash com encadeamento separado (chave-valor)."""

    def __init__(self, tamanho=16):
        self.tamanho = tamanho
        self.buckets = [[] for _ in range(tamanho)]

    def _indice(self, chave):
        return hash(chave) % self.tamanho

    def inserir(self, chave, valor):
        indice = self._indice(chave)
        for i, (k, _) in enumerate(self.buckets[indice]):
            if k == chave:
                self.buckets[indice][i] = (chave, valor)
                return
        self.buckets[indice].append((chave, valor))

    def buscar(self, chave):
        indice = self._indice(chave)
        for k, valor in self.buckets[indice]:
            if k == chave:
                return valor
        return None

    def itens(self):
        for bucket in self.buckets:
            for chave, valor in bucket:
                yield chave, valor
