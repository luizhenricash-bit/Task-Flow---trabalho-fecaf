# 📋 TaskFlow — Sistema de Gerenciamento de Tarefas

> Desenvolvido para a disciplina de Engenharia de Software  
> Empresa fictícia: **TechFlow Solutions** | Cliente: Startup de Logística

---

## 📌 Objetivo do Projeto

O **TaskFlow** é um sistema de gerenciamento de tarefas desenvolvido para atender às necessidades de uma startup de logística que busca:

- Acompanhar o fluxo de trabalho em **tempo real**
- **Priorizar tarefas críticas** por nível de urgência
- Monitorar o **desempenho da equipe** através de status e histórico
- Aplicar as boas práticas de **metodologias ágeis**

---

## 🎯 Escopo Inicial

O sistema contempla as seguintes funcionalidades essenciais:

- ✅ **CRUD completo** de tarefas (Criar, Listar, Atualizar, Deletar)
- ✅ **Classificação por prioridade**: baixa, média e alta
- ✅ **Controle de status**: A Fazer → Em Progresso → Concluído
- ✅ **Filtros** de listagem por status
- ✅ **Validações** de entrada com tratamento de erros
- ✅ **Testes automatizados** cobrindo todas as operações
- ✅ **Pipeline de CI/CD** com GitHub Actions

---

## 🔄 Metodologia Ágil Adotada

Este projeto utiliza uma abordagem **híbrida Scrum + Kanban**:

| Aspecto | Ferramenta |
|---|---|
| Quadro de tarefas | GitHub Projects (Kanban) |
| Organização do trabalho | Sprints curtas (Scrum) |
| Controle de fluxo | Colunas: A Fazer / Em Progresso / Concluído |
| Rastreabilidade | Commits semânticos + Issues |
| Integração contínua | GitHub Actions |

---

## 📁 Estrutura do Repositório

```
taskflow/
├── src/
│   ├── __init__.py
│   └── task_manager.py      # Módulo principal — Classes Tarefa e GerenciadorTarefas
├── tests/
│   ├── __init__.py
│   └── test_task_manager.py # Testes automatizados com Pytest (20+ casos)
├── docs/
│   └── diagramas_uml.md     # Diagramas de Casos de Uso e Classes
├── .github/
│   └── workflows/
│       └── ci.yml           # Pipeline CI/CD com GitHub Actions
├── main.py                  # Interface de demonstração CLI
├── requirements.txt         # Dependências do projeto
└── README.md                # Este arquivo
```

---

## 🚀 Como Executar o Projeto

### Pré-requisitos

- Python 3.9 ou superior
- pip (gerenciador de pacotes do Python)

### Instalação

```bash
# 1. Clone o repositório
git clone https://github.com/luizhenricash-bit/Task-Flow---trabalho-fecaf
cd taskflow

# 2. (Opcional) Crie um ambiente virtual
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows

# 3. Instale as dependências
pip install -r requirements.txt
```

### Executar o sistema

```bash
python main.py
```

### Executar os testes

```bash
# Rodar todos os testes com detalhes
pytest tests/ -v

# Com relatório de cobertura
pytest tests/ --cov=src --cov-report=term-missing
```

---

## 🧪 Testes Automatizados

Os testes foram implementados com **Pytest** e cobrem:

| Categoria | Nº de Testes | O que valida |
|---|---|---|
| Classe Tarefa | 5 | Criação, validações de título, prioridade e status |
| CREATE | 4 | Criação de tarefas, incremento de ID, validações |
| READ | 5 | Listagem, filtros por status, busca por ID |
| UPDATE | 5 | Atualização de campos, validações de entrada |
| DELETE | 4 | Remoção, verificação pós-delete, erros |

**Total: 23 casos de teste**

---

## ⚙️ Pipeline de CI/CD (GitHub Actions)

A cada `push` ou `pull request` para a branch `main`, o pipeline automaticamente:

1. 🔍 Faz checkout do código
2. 🐍 Configura o ambiente Python 3.11
3. 📦 Instala as dependências
4. 🧪 Executa todos os testes com Pytest
5. 📊 Gera relatório de cobertura de código

---

## 🔄 Mudança de Escopo — Sprint 2

### Justificativa

Durante o desenvolvimento, o cliente (startup de logística) identificou a necessidade de um **sistema de notificações por prazo**, pois tarefas sem data de vencimento causavam atrasos nas entregas.

### Alteração Implementada

Foi adicionado o campo `prazo` à classe `Tarefa`, permitindo:
- Definir data limite para cada tarefa
- Identificar tarefas **vencidas** automaticamente
- Filtrar tarefas por proximidade do prazo

### Impacto no Kanban

- ➕ Novo card adicionado: *"Adicionar campo de prazo às tarefas"*
- ➕ Novo card adicionado: *"Implementar filtro de tarefas vencidas"*
- 🔄 Cards movidos para "Em Progresso" e "Concluído" conforme implementação

---

## 👥 Equipe

- **Desenvolvedor / Gestor do Projeto**: [Seu Nome]
- **Disciplina**: Engenharia de Software
- **Instituição**: [Nome da Faculdade]

---

## 📚 Referências

- [GitHub Docs — GitHub Actions](https://docs.github.com/en/actions)
- [Pytest Documentation](https://docs.pytest.org/)
- Pressman, R. S. — *Engenharia de Software: Uma Abordagem Profissional*
- Sommerville, I. — *Engenharia de Software*, 10ª edição
