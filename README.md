# Lista Telefônica

Agenda de contatos em linha de comando, feita em Python, usando uma **ArrayList implementada do zero** (array dinâmico que dobra de capacidade quando enche) como estrutura de dados.

## Funcionalidades

- Listar todos os contatos
- Adicionar contato (nome e telefone)
- Buscar por nome (parcial, sem diferenciar maiúsculas/minúsculas)
- Remover por nome (pede para escolher quando há mais de um resultado)
- Atualizar telefone

## Arquivos

| Arquivo | Descrição |
|---|---|
| `array_list.py` | Classe `ArrayList`: `add`, `insertAt`, `get`, `remove`, `removeAt`, `removeAll`, `size`, `capacity`, `resizeMemory` |
| `lista_telefonica.py` | Classes `Contato` e `ListaTelefonica` e o menu interativo |

## Como rodar

Requer Python 3.8+ (sem dependências externas).

```bash
python lista_telefonica.py
```

O programa já inicia com 5 contatos de exemplo e mostra um menu numerado (0 para sair).

## Autor

**Emanuel Borges Moraes** — [@EmanuelBmoraes7](https://github.com/EmanuelBmoraes7)
