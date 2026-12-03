"""
Fila de Prioridade implementada do zero (lista encadeada ordenada).

Regra da disciplina: nada de list.append, queue.Queue, collections.deque
ou sorted() para a estrutura principal. Aqui tudo é feito com nós e ponteiros.

Ordem de atendimento:
  1º pela prioridade (Crítica > Alta > Média > Baixa)
  2º pela ordem de chegada (menor id primeiro) -> FIFO dentro da mesma prioridade
"""


def peso_prioridade(prioridade: str) -> int:
    """Converte o texto da prioridade em número (menor = mais urgente)."""
    if not prioridade:
        return 5
    p = prioridade.lower().strip()
    if "crítica" in p or "critica" in p:
        return 1
    if "alta" in p:
        return 2
    if "média" in p or "media" in p:
        return 3
    if "baixa" in p:
        return 4
    return 5


class No:
    """Um nó da fila: guarda o chamado e aponta para o próximo."""

    def __init__(self, chamado: dict):
        self.chamado = chamado
        self.peso = peso_prioridade(chamado.get("prioridade", ""))
        self.ordem = int(chamado.get("id") or 0)
        self.proximo = None


class FilaPrioridade:
    def __init__(self):
        self.inicio = None   # nó mais urgente (o próximo a ser atendido)
        self.tamanho = 0

    def esta_vazia(self) -> bool:
        return self.inicio is None

    def _vem_antes(self, a: No, b: No) -> bool:
        """True se o nó 'a' deve ser atendido antes do nó 'b'."""
        if a.peso != b.peso:
            return a.peso < b.peso
        return a.ordem < b.ordem

    def enqueue(self, chamado: dict) -> None:
        """Insere o chamado já na posição correta (inserção ordenada). O(n)."""
        novo = No(chamado)

        # Caso 1: fila vazia ou o novo é mais urgente que o primeiro
        if self.inicio is None or self._vem_antes(novo, self.inicio):
            novo.proximo = self.inicio
            self.inicio = novo
        else:
            # Caso 2: percorre até achar onde encaixar
            atual = self.inicio
            while atual.proximo is not None and not self._vem_antes(novo, atual.proximo):
                atual = atual.proximo
            novo.proximo = atual.proximo
            atual.proximo = novo

        self.tamanho += 1

    def dequeue(self) -> dict:
        """Remove e retorna o chamado mais urgente. O(1)."""
        if self.esta_vazia():
            return None
        removido = self.inicio
        self.inicio = removido.proximo
        removido.proximo = None
        self.tamanho -= 1
        return removido.chamado

    def peek(self) -> dict:
        """Mostra o próximo chamado sem remover."""
        return None if self.esta_vazia() else self.inicio.chamado

    def __iter__(self):
        """Percorre a fila do mais urgente ao menos urgente (sem remover)."""
        atual = self.inicio
        while atual is not None:
            yield atual.chamado
            atual = atual.proximo

    def __len__(self):
        return self.tamanho


if __name__ == "__main__":
    # Teste rápido: python models/fila_prioridade.py
    fila = FilaPrioridade()
    fila.enqueue({"id": 1, "descricao": "Mouse falhando", "prioridade": "Baixa"})
    fila.enqueue({"id": 2, "descricao": "Servidor caiu", "prioridade": "Crítica"})
    fila.enqueue({"id": 3, "descricao": "Esqueci a senha", "prioridade": "Média"})
    fila.enqueue({"id": 4, "descricao": "Internet lenta no setor", "prioridade": "Alta"})
    fila.enqueue({"id": 5, "descricao": "ERP fora do ar", "prioridade": "Crítica"})

    print(f"Chamados na fila: {len(fila)}")
    print("Próximo:", fila.peek()["descricao"])
    print("\nAtendendo em ordem:")
    while not fila.esta_vazia():
        c = fila.dequeue()
        print(f"  #{c['id']} [{c['prioridade']}] {c['descricao']}")
