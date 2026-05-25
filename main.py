# =============================================================================
# main.py
# Ponto de entrada da aplicação — Interface de linha de comando (CLI)
# Demonstra todas as operações CRUD do sistema de tarefas
# =============================================================================

import sys
import os

# Garante que o Python encontre o pacote 'src' ao executar direto da raiz
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from src.task_manager import GerenciadorTarefas


def exibir_separador(titulo: str = ""):
    """Exibe uma linha separadora para organizar o output no terminal."""
    print("\n" + "=" * 55)
    if titulo:
        print(f"  {titulo}")
        print("=" * 55)


def exibir_tarefa(tarefa):
    """Formata e exibe os dados de uma tarefa no terminal."""
    print(f"  ID       : {tarefa.id}")
    print(f"  Título   : {tarefa.titulo}")
    print(f"  Descrição: {tarefa.descricao}")
    print(f"  Prioridade: {tarefa.prioridade.upper()}")
    print(f"  Status   : {tarefa.status}")
    print(f"  Criado em: {tarefa.criado_em}")
    print("-" * 40)


def main():
    print("\n╔══════════════════════════════════════════════════╗")
    print("║   TaskFlow — Sistema de Gerenciamento de Tarefas  ║")
    print("║         TechFlow Solutions  |  Python CRUD         ║")
    print("╚══════════════════════════════════════════════════╝")

    gerenciador = GerenciadorTarefas()

    # ------------------------------------------------------------------
    # CREATE — Criando tarefas iniciais
    # ------------------------------------------------------------------
    exibir_separador("1. CRIANDO TAREFAS (CREATE)")

    t1 = gerenciador.criar_tarefa(
        titulo="Configurar ambiente de desenvolvimento",
        descricao="Instalar Python, pip, VSCode e dependências do projeto.",
        prioridade="alta",
    )
    t2 = gerenciador.criar_tarefa(
        titulo="Implementar autenticação de usuários",
        descricao="Criar sistema de login com validação de credenciais.",
        prioridade="alta",
    )
    t3 = gerenciador.criar_tarefa(
        titulo="Criar tela de listagem de tarefas",
        descricao="Interface para exibir tarefas com filtros de status.",
        prioridade="media",
    )
    t4 = gerenciador.criar_tarefa(
        titulo="Escrever documentação do projeto",
        descricao="README, comentários de código e guia de instalação.",
        prioridade="baixa",
    )

    print(f"  ✔ {t1.titulo} [ID {t1.id}]")
    print(f"  ✔ {t2.titulo} [ID {t2.id}]")
    print(f"  ✔ {t3.titulo} [ID {t3.id}]")
    print(f"  ✔ {t4.titulo} [ID {t4.id}]")
    print(f"\n  Total de tarefas criadas: {gerenciador.total_tarefas()}")

    # ------------------------------------------------------------------
    # READ — Listando tarefas
    # ------------------------------------------------------------------
    exibir_separador("2. LISTANDO TAREFAS (READ)")

    print("  Todas as tarefas:")
    for tarefa in gerenciador.listar_tarefas():
        exibir_tarefa(tarefa)

    # ------------------------------------------------------------------
    # UPDATE — Atualizando status e prioridade
    # ------------------------------------------------------------------
    exibir_separador("3. ATUALIZANDO TAREFAS (UPDATE)")

    gerenciador.atualizar_tarefa(id=1, status="concluido")
    gerenciador.atualizar_tarefa(id=2, status="em_progresso")
    gerenciador.atualizar_tarefa(id=3, prioridade="alta")

    print("  Tarefas após atualização:")
    for tarefa in gerenciador.listar_tarefas():
        print(f"  [{tarefa.id}] {tarefa.titulo} → {tarefa.status} | prioridade: {tarefa.prioridade}")

    # ------------------------------------------------------------------
    # READ com filtro — Listar por status
    # ------------------------------------------------------------------
    exibir_separador("4. FILTRANDO POR STATUS (READ com filtro)")

    em_progresso = gerenciador.listar_tarefas(status="em_progresso")
    print(f"  Tarefas 'em_progresso': {len(em_progresso)}")
    for t in em_progresso:
        print(f"    → {t.titulo}")

    concluidas = gerenciador.listar_tarefas(status="concluido")
    print(f"\n  Tarefas 'concluido': {len(concluidas)}")
    for t in concluidas:
        print(f"    → {t.titulo}")

    # ------------------------------------------------------------------
    # DELETE — Removendo uma tarefa
    # ------------------------------------------------------------------
    exibir_separador("5. REMOVENDO UMA TAREFA (DELETE)")

    gerenciador.deletar_tarefa(id=4)
    print(f"  Tarefa ID 4 removida.")
    print(f"  Total restante: {gerenciador.total_tarefas()} tarefas")

    # ------------------------------------------------------------------
    # Resumo final
    # ------------------------------------------------------------------
    exibir_separador("RESUMO FINAL DO SISTEMA")
    print("  Tarefas restantes no sistema:\n")
    for tarefa in gerenciador.listar_tarefas():
        status_icone = {"a_fazer": "📋", "em_progresso": "🔄", "concluido": "✅"}
        icone = status_icone.get(tarefa.status, "❓")
        print(f"  {icone} [{tarefa.id}] {tarefa.titulo} ({tarefa.prioridade})")

    print("\n  Sistema funcionando corretamente! ✔")
    print("=" * 55 + "\n")


if __name__ == "__main__":
    main()
