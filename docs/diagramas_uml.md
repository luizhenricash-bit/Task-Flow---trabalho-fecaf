# Diagramas UML — TaskFlow

## Diagrama de Casos de Uso

```
+----------------------------------------------------------+
|              Sistema TaskFlow                            |
|                                                          |
|   [Criar Tarefa]         [Listar Tarefas]                |
|         |                      |                         |
|   [Atualizar Tarefa]     [Filtrar por Status]            |
|         |                                                |
|   [Deletar Tarefa]       [Buscar por ID]                 |
|                                                          |
+----------------------------------------------------------+
          ^                      ^
          |                      |
     [Usuário]            [Sistema CI/CD]
```

## Diagrama de Classes

```
+------------------------+
|        Tarefa          |
+------------------------+
| - id: int              |
| - titulo: str          |
| - descricao: str       |
| - prioridade: str      |
| - status: str          |
| - criado_em: str       |
+------------------------+
| + to_dict(): dict      |
| + __repr__(): str      |
+------------------------+
           |
           | usa
           v
+---------------------------+
|   GerenciadorTarefas      |
+---------------------------+
| - _tarefas: dict          |
| - _proximo_id: int        |
+---------------------------+
| + criar_tarefa(): Tarefa  |
| + listar_tarefas(): list  |
| + buscar_tarefa(): Tarefa |
| + atualizar_tarefa()      |
| + deletar_tarefa(): bool  |
| + total_tarefas(): int    |
+---------------------------+
```
