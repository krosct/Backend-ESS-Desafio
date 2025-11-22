# 🚀 API RESTful para Gerenciamento de Tarefas

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-2.x-lightgrey?style=for-the-badge&logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-Database-07405e?style=for-the-badge&logo=sqlite)

## 📝 Descrição

Este projeto é uma API RESTful desenvolvida como parte de um desafio Back-end. O objetivo é fornecer um sistema simples e eficiente para gerenciamento de tarefas (To-Do List), permitindo operações de criação, leitura, atualização e exclusão (CRUD), além de filtragem por status.

O projeto foi construído prezando pela organização modular, validação de dados e boas práticas de desenvolvimento utilizando **Python** e **Flask**.

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python
* **Framework:** Flask (para rotas e gerenciamento de requisições HTTP)
* **Banco de Dados:** SQLite (nativo do Python, sem necessidade de instalação externa)
* **Ferramentas:** VSCode, Insomnia (para testes), Git/GitHub.

---

## ✨ Funcionalidades

* **Criar Tarefa:** Adiciona uma nova tarefa com título, descrição, status e data de vencimento.
* **Listar Tarefas:** Retorna todas as tarefas cadastradas.
* **Filtrar por Status:** Permite listar apenas tarefas "pendente", "realizando" ou "concluída".
* **Buscar por ID:** Detalha uma tarefa específica.
* **Atualizar Tarefa:** Atualiza dados de uma tarefa existente (com validação de dados).
* **Deletar Tarefa:** Remove uma tarefa do banco de dados.

---

## ⚙️ Como Rodar o Projeto

Siga os passos abaixo para executar a API no seu ambiente local (Windows).

### 1. Pré-requisitos
Certifique-se de ter o [Python](https://www.python.org/) instalado em sua máquina.

### 2. Instalação

Clone este repositório (ou baixe os arquivos):

```bash
git clone https://github.com/krosct/Backend-ESS-Desafio.git
cd Backend-ESS-Desafio
```

Crie e ative o ambiente virtual:

```bash
# C ria o ambiente
python -m venv .venv

# Ativa o ambiente (Windows PowerShell)
.\.venv\Scripts\activate

# Ou
# Ativa o ambiente (Linux)
source ./.venv/bin/activate
```

Instale as dependências:

```bash
pip install flask
```

### 3. Execução

Inicie o servidor:

```bash
python app.py
```

O terminal exibirá: Running on http://127.0.0.1:5000. A API está pronta para uso!

---

## 📡 Documentação da API (Endpoints)

### 1️⃣ Criar Tarefa
* **Rota:** POST /tarefas
* **Corpo (JSON):**

```json
    {
      "titulo": "Estudar Python",
      "descricao": "Revisar decoradores e rotas",
      "status": "pendente",
      "data_vencimento": "2024-12-20"
    }
```

* **Regras:**
    * status aceitos: "pendente", "realizando", "concluída".
    * data_vencimento: Formato AAAA-MM-DD (Opcional).

### 2️⃣ Listar Tarefas
* **Rota:** GET /tarefas
* **Filtro (Opcional):** GET /tarefas?status=pendente
* **Resposta:** Lista de todas as tarefas ou filtradas pelo status.

### 3️⃣ Buscar Tarefa por ID
* **Rota:** GET /tarefas/{id}
* **Exemplo:** GET /tarefas/1

### 4️⃣ Atualizar Tarefa
* **Rota:** PUT /tarefas/{id}
* **Corpo (JSON):** Você pode enviar apenas os campos que deseja alterar.

```json
    {
      "status": "concluída",
      "titulo": "Estudar Python Avançado"
    }
```

* **Nota:** O sistema valida se a nova data ou novo status são válidos antes de salvar.

### 5️⃣ Deletar Tarefa
* **Rota:** DELETE /tarefas/{id}
* **Sucesso:** Retorna status 200 com mensagem de remoção.

---

## 🧪 Testando com Insomnia

Para testar as rotas, importe as URLs acima no **Insomnia** ou **Postman**.
Certifique-se de selecionar o formato **JSON** no corpo das requisições POST e PUT.

---

## 👨‍💻 Autor

Desenvolvido por **[Gabriel Monteiro Silva](https://github.com/krosct)**