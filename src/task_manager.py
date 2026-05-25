# =============================================================================
# task_manager.py
# Sistema de Gerenciamento de Tarefas - TechFlow Solutions
# Descrição: Módulo principal com operações CRUD para tarefas
# =============================================================================

from datetime import datetime


# Prioridades válidas para uma tarefa
PRIORIDADES_VALIDAS = ["baixa", "media", "alta"]

# Status válidos para uma tarefa
STATUS_VALIDOS = ["a_fazer", "em_progresso", "concluido"]


class Tarefa:
    """
    Representa uma tarefa no sistema de gerenciamento.

    Atributos:
        id (int): Identificador único da tarefa
        titulo (str): Título descritivo da tarefa
        descricao (str): Descrição detalhada
        prioridade (str): Nível de prioridade (baixa, media, alta)
        status (str): Estado atual (a_fazer, em_progresso, concluido)
        criado_em (str): Data e hora de criação
    """

    def __init__(self, id: int, titulo: str, descricao: str,
                 prioridade: str = "media", status: str = "a_fazer", prazo: str = None):
        # Validações antes de criar a tarefa
        if not titulo or not titulo.strip():
            raise ValueError("O título da tarefa não pode ser vazio.")
        if prioridade not in PRIORIDADES_VALIDAS:
            raise ValueError(f"Prioridade inválida. Use: {PRIORIDADES_VALIDAS}")
        if status not in STATUS_VALIDOS:
            raise ValueError(f"Status inválido. Use: {STATUS_VALIDOS}")

        self.id = id
        self.titulo = titulo.strip()
        self.descricao = descricao.strip()
        self.prioridade = prioridade
        self.status = status
        self.prazo = prazo
        self.criado_em = datetime.now().strftime("%d/%m/%Y %H:%M")

    def to_dict(self) -> dict:
        """Converte a tarefa em dicionário (útil para exibição e serialização)."""
        return {
            "id": self.id,
            "titulo": self.titulo,
            "descricao": self.descricao,
            "prioridade": self.prioridade,
            "status": self.status,
            "prazo": self.prazo,
            "criado_em": self.criado_em,
        }

    def __repr__(self):
        prazo_str = f", prazo='{self.prazo}'" if self.prazo else ""
        return (f"Tarefa(id={self.id}, titulo='{self.titulo}', "
                f"prioridade='{self.prioridade}', status='{self.status}'{prazo_str})")


class GerenciadorTarefas:
    """
    Gerencia o ciclo de vida das tarefas com operações CRUD.

    CRUD:
        Create  → criar_tarefa()
        Read    → listar_tarefas(), buscar_tarefa()
        Update  → atualizar_tarefa()
        Delete  → deletar_tarefa()
    """

    def __init__(self):
        # Dicionário principal: chave = id, valor = objeto Tarefa
        self._tarefas: dict[int, Tarefa] = {}
        # Contador autoincremental de IDs
        self._proximo_id: int = 1

    # -------------------------------------------------------------------------
    # CREATE — Criar uma nova tarefa
    # -------------------------------------------------------------------------
    def criar_tarefa(self, titulo: str, descricao: str = "",
                     prioridade: str = "media", prazo: str = None) -> Tarefa:
        """
        Cria e armazena uma nova tarefa.

        Args:
            titulo: Título da tarefa (obrigatório)
            descricao: Descrição opcional
            prioridade: 'baixa', 'media' ou 'alta' (padrão: 'media')

        Returns:
            O objeto Tarefa criado.
        """
        nova_tarefa = Tarefa(
            id=self._proximo_id,
            titulo=titulo,
            descricao=descricao,
            prioridade=prioridade,
            prazo=prazo
        )
        self._tarefas[self._proximo_id] = nova_tarefa
        self._proximo_id += 1
        return nova_tarefa

    # -------------------------------------------------------------------------
    # READ — Ler/listar tarefas
    # -------------------------------------------------------------------------
    def listar_tarefas(self, status: str = None) -> list[Tarefa]:
        """
        Lista todas as tarefas, com filtro opcional por status.

        Args:
            status: Filtra por 'a_fazer', 'em_progresso' ou 'concluido'.
                    Se None, retorna todas.

        Returns:
            Lista de objetos Tarefa.
        """
        tarefas = list(self._tarefas.values())
        if status:
            tarefas = [t for t in tarefas if t.status == status]
        return tarefas

    def buscar_tarefa(self, id: int) -> Tarefa:
        """
        Busca uma tarefa pelo seu ID.

        Args:
            id: Identificador único da tarefa.

        Returns:
            O objeto Tarefa encontrado.

        Raises:
            KeyError: Se nenhuma tarefa com o ID informado existir.
        """
        if id not in self._tarefas:
            raise KeyError(f"Tarefa com id={id} não encontrada.")
        return self._tarefas[id]

    # -------------------------------------------------------------------------
    # UPDATE — Atualizar uma tarefa existente
    # -------------------------------------------------------------------------
    def atualizar_tarefa(self, id: int, titulo: str = None,
                         descricao: str = None, prioridade: str = None,
                         status: str = None, prazo: str = None) -> Tarefa:
        """
        Atualiza os campos de uma tarefa existente.
        Apenas os campos informados (não-None) serão alterados.

        Args:
            id: ID da tarefa a atualizar.
            titulo: Novo título (opcional).
            descricao: Nova descrição (opcional).
            prioridade: Nova prioridade (opcional).
            status: Novo status (opcional).

        Returns:
            O objeto Tarefa atualizado.
        """
        tarefa = self.buscar_tarefa(id)

        if titulo is not None:
            if not titulo.strip():
                raise ValueError("O título não pode ser vazio.")
            tarefa.titulo = titulo.strip()

        if descricao is not None:
            tarefa.descricao = descricao.strip()

        if prioridade is not None:
            if prioridade not in PRIORIDADES_VALIDAS:
                raise ValueError(f"Prioridade inválida. Use: {PRIORIDADES_VALIDAS}")
            tarefa.prioridade = prioridade

        if status is not None:
            if status not in STATUS_VALIDOS:
                raise ValueError(f"Status inválido. Use: {STATUS_VALIDOS}")
            tarefa.status = status

        if prazo is not None:
            tarefa.prazo = prazo

        return tarefa

    # -------------------------------------------------------------------------
    # DELETE — Remover uma tarefa
    # -------------------------------------------------------------------------
    def deletar_tarefa(self, id: int) -> bool:
        """
        Remove uma tarefa pelo ID.

        Args:
            id: ID da tarefa a remover.

        Returns:
            True se deletada com sucesso.

        Raises:
            KeyError: Se a tarefa não existir.
        """
        self.buscar_tarefa(id)  # Garante que existe antes de deletar
        del self._tarefas[id]
        return True

    def total_tarefas(self) -> int:
        """Retorna o número total de tarefas cadastradas."""
        return len(self._tarefas)
