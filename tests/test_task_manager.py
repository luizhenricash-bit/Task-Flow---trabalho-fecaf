# =============================================================================
# tests/test_task_manager.py
# Testes automatizados com Pytest — TechFlow Solutions
# Cobre todas as operações CRUD e validações do sistema
# =============================================================================

import sys
import os
import pytest

# Adiciona o diretório raiz ao path para importar o pacote src
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.task_manager import Tarefa, GerenciadorTarefas


# =============================================================================
# FIXTURES — Configurações reutilizáveis entre os testes
# =============================================================================

@pytest.fixture
def gerenciador():
    """Cria um GerenciadorTarefas limpo para cada teste."""
    return GerenciadorTarefas()


@pytest.fixture
def gerenciador_com_tarefas(gerenciador):
    """Cria um gerenciador já com 3 tarefas pré-cadastradas."""
    gerenciador.criar_tarefa("Tarefa Alpha", "Descrição A", "alta")
    gerenciador.criar_tarefa("Tarefa Beta", "Descrição B", "media")
    gerenciador.criar_tarefa("Tarefa Gamma", "Descrição C", "baixa")
    return gerenciador


# =============================================================================
# TESTES — Classe Tarefa
# =============================================================================

class TestTarefa:
    """Testes unitários para a classe Tarefa."""

    def test_criacao_tarefa_valida(self):
        """Verifica se uma tarefa é criada corretamente com dados válidos."""
        tarefa = Tarefa(id=1, titulo="Nova Tarefa", descricao="Descrição", prioridade="alta")
        assert tarefa.id == 1
        assert tarefa.titulo == "Nova Tarefa"
        assert tarefa.descricao == "Descrição"
        assert tarefa.prioridade == "alta"
        assert tarefa.status == "a_fazer"  # status padrão
        assert tarefa.prazo is None

    def test_tarefa_titulo_vazio_levanta_erro(self):
        """Título vazio deve gerar ValueError."""
        with pytest.raises(ValueError, match="título"):
            Tarefa(id=1, titulo="", descricao="Desc")

    def test_tarefa_titulo_apenas_espacos_levanta_erro(self):
        """Título com apenas espaços deve gerar ValueError."""
        with pytest.raises(ValueError):
            Tarefa(id=1, titulo="   ", descricao="Desc")

    def test_tarefa_prioridade_invalida_levanta_erro(self):
        """Prioridade fora dos valores permitidos deve gerar ValueError."""
        with pytest.raises(ValueError, match="Prioridade"):
            Tarefa(id=1, titulo="Tarefa", descricao="Desc", prioridade="urgente")

    def test_tarefa_status_invalido_levanta_erro(self):
        """Status fora dos valores permitidos deve gerar ValueError."""
        with pytest.raises(ValueError, match="Status"):
            Tarefa(id=1, titulo="Tarefa", descricao="Desc", status="pausado")

    def test_tarefa_to_dict(self):
        """Verifica se to_dict() retorna todos os campos esperados."""
        tarefa = Tarefa(id=5, titulo="Teste Dict", descricao="Desc", prioridade="baixa")
        d = tarefa.to_dict()
        assert d["id"] == 5
        assert d["titulo"] == "Teste Dict"
        assert d["prioridade"] == "baixa"
        assert "criado_em" in d
        assert "prazo" in d

    def test_tarefa_com_prazo(self):
        """Verifica se a tarefa aceita o campo de prazo."""
        tarefa = Tarefa(id=6, titulo="Prazo", descricao="Desc", prazo="31/12/2025")
        assert tarefa.prazo == "31/12/2025"


# =============================================================================
# TESTES — CREATE
# =============================================================================

class TestCriarTarefa:
    """Testes para a operação CREATE do GerenciadorTarefas."""

    def test_criar_tarefa_retorna_objeto_tarefa(self, gerenciador):
        """criar_tarefa() deve retornar um objeto do tipo Tarefa."""
        tarefa = gerenciador.criar_tarefa("Minha Tarefa", "Desc", "media")
        assert isinstance(tarefa, Tarefa)

    def test_criar_tarefa_incrementa_id(self, gerenciador):
        """IDs devem ser incrementados automaticamente a cada nova tarefa."""
        t1 = gerenciador.criar_tarefa("T1", "Desc", prazo="10/10/2025")
        t2 = gerenciador.criar_tarefa("T2", "Desc")
        assert t1.id == 1
        assert t1.prazo == "10/10/2025"
        assert t2.id == 2

    def test_criar_tarefa_aumenta_total(self, gerenciador):
        """Criar tarefas deve aumentar o total_tarefas()."""
        assert gerenciador.total_tarefas() == 0
        gerenciador.criar_tarefa("T1", "Desc")
        assert gerenciador.total_tarefas() == 1
        gerenciador.criar_tarefa("T2", "Desc")
        assert gerenciador.total_tarefas() == 2

    def test_criar_tarefa_titulo_invalido(self, gerenciador):
        """Criar tarefa com título vazio deve lançar erro."""
        with pytest.raises(ValueError):
            gerenciador.criar_tarefa("", "Desc")


# =============================================================================
# TESTES — READ
# =============================================================================

class TestListarBuscarTarefas:
    """Testes para as operações READ do GerenciadorTarefas."""

    def test_listar_retorna_todas_tarefas(self, gerenciador_com_tarefas):
        """listar_tarefas() sem filtro deve retornar todas as tarefas."""
        tarefas = gerenciador_com_tarefas.listar_tarefas()
        assert len(tarefas) == 3

    def test_listar_com_filtro_status(self, gerenciador_com_tarefas):
        """listar_tarefas(status=...) deve retornar apenas as tarefas do status."""
        gerenciador_com_tarefas.atualizar_tarefa(1, status="concluido")
        concluidas = gerenciador_com_tarefas.listar_tarefas(status="concluido")
        assert len(concluidas) == 1
        assert concluidas[0].titulo == "Tarefa Alpha"

    def test_listar_gerenciador_vazio(self, gerenciador):
        """Listar em gerenciador sem tarefas deve retornar lista vazia."""
        assert gerenciador.listar_tarefas() == []

    def test_buscar_tarefa_existente(self, gerenciador_com_tarefas):
        """buscar_tarefa() deve retornar a tarefa correta pelo ID."""
        tarefa = gerenciador_com_tarefas.buscar_tarefa(2)
        assert tarefa.titulo == "Tarefa Beta"

    def test_buscar_tarefa_inexistente_levanta_erro(self, gerenciador):
        """buscar_tarefa() com ID inválido deve lançar KeyError."""
        with pytest.raises(KeyError):
            gerenciador.buscar_tarefa(999)


# =============================================================================
# TESTES — UPDATE
# =============================================================================

class TestAtualizarTarefa:
    """Testes para a operação UPDATE do GerenciadorTarefas."""

    def test_atualizar_status(self, gerenciador_com_tarefas):
        """Deve atualizar o status de uma tarefa corretamente."""
        gerenciador_com_tarefas.atualizar_tarefa(1, status="em_progresso")
        tarefa = gerenciador_com_tarefas.buscar_tarefa(1)
        assert tarefa.status == "em_progresso"

    def test_atualizar_titulo(self, gerenciador_com_tarefas):
        """Deve atualizar o título de uma tarefa corretamente."""
        gerenciador_com_tarefas.atualizar_tarefa(2, titulo="Título Atualizado")
        tarefa = gerenciador_com_tarefas.buscar_tarefa(2)
        assert tarefa.titulo == "Título Atualizado"

    def test_atualizar_prioridade(self, gerenciador_com_tarefas):
        """Deve atualizar a prioridade corretamente."""
        gerenciador_com_tarefas.atualizar_tarefa(3, prioridade="alta", prazo="01/01/2026")
        tarefa = gerenciador_com_tarefas.buscar_tarefa(3)
        assert tarefa.prioridade == "alta"
        assert tarefa.prazo == "01/01/2026"

    def test_atualizar_status_invalido(self, gerenciador_com_tarefas):
        """Status inválido no update deve lançar ValueError."""
        with pytest.raises(ValueError):
            gerenciador_com_tarefas.atualizar_tarefa(1, status="bloqueado")

    def test_atualizar_tarefa_inexistente(self, gerenciador):
        """Atualizar tarefa com ID inexistente deve lançar KeyError."""
        with pytest.raises(KeyError):
            gerenciador.atualizar_tarefa(99, status="concluido")


# =============================================================================
# TESTES — DELETE
# =============================================================================

class TestDeletarTarefa:
    """Testes para a operação DELETE do GerenciadorTarefas."""

    def test_deletar_tarefa_existente(self, gerenciador_com_tarefas):
        """Deletar tarefa existente deve reduzir o total."""
        gerenciador_com_tarefas.deletar_tarefa(1)
        assert gerenciador_com_tarefas.total_tarefas() == 2

    def test_tarefa_deletada_nao_existe_mais(self, gerenciador_com_tarefas):
        """Após deletar, buscar a mesma tarefa deve lançar KeyError."""
        gerenciador_com_tarefas.deletar_tarefa(1)
        with pytest.raises(KeyError):
            gerenciador_com_tarefas.buscar_tarefa(1)

    def test_deletar_tarefa_retorna_true(self, gerenciador_com_tarefas):
        """deletar_tarefa() deve retornar True em caso de sucesso."""
        resultado = gerenciador_com_tarefas.deletar_tarefa(2)
        assert resultado is True

    def test_deletar_tarefa_inexistente_levanta_erro(self, gerenciador):
        """Deletar tarefa com ID inexistente deve lançar KeyError."""
        with pytest.raises(KeyError):
            gerenciador.deletar_tarefa(999)
