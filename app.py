import sqlite3
from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)
DB_NAME = "tarefas.db"

# --- Módulo de Banco de Dados ---
def init_db():
    """Cria a tabela de tarefas se ela não existir."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descricao TEXT,
            status TEXT NOT NULL,
            data_vencimento TEXT
        )
    ''')
    conn.commit()
    conn.close()

def get_db_connection():
    """Estabelece conexão com o banco e retorna as linhas como dicionários."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row # Permite acessar colunas pelo nome
    return conn

# --- Inicialização ---
# Roda a criação do banco ao iniciar o código
with app.app_context():
    init_db()

# --- Rotas da API ---

# 1. Listar todas as tarefas
@app.route('/tarefas', methods=['GET'])
def listar_tarefas():
    status_filtro = request.args.get('status') # Pega o filtro da URL (?status=...)
    conn = get_db_connection()
    
    if status_filtro:
        tarefas_db = conn.execute('SELECT * FROM tarefas WHERE status = ?', (status_filtro,)).fetchall()
    else:
        tarefas_db = conn.execute('SELECT * FROM tarefas').fetchall()
    
    conn.close()
    
    # Converte o resultado do banco para uma lista de dicionários (JSON)
    lista_tarefas = [dict(tarefa) for tarefa in tarefas_db]
    return jsonify(lista_tarefas), 200

# 2. Buscar tarefa por ID
@app.route('/tarefas/<int:id>', methods=['GET'])
def obter_tarefa(id):
    conn = get_db_connection()
    tarefa = conn.execute('SELECT * FROM tarefas WHERE id = ?', (id,)).fetchone()
    conn.close()

    if tarefa is None:
        return jsonify({'erro': 'Tarefa não encontrada'}), 404

    return jsonify(dict(tarefa)), 200

# 3. Criar tarefa
@app.route('/tarefas', methods=['POST'])
def criar_tarefa():
    dados = request.get_json()
    
    # Validações
    if not dados.get('titulo') or not dados.get('status'):
        return jsonify({'erro': 'Titulo e Status são obrigatórios'}), 400
    
    if dados['status'] not in ['pendente', 'realizando', 'concluída']:
        return jsonify({'erro': 'Status inválido'}), 400

    # Validação de data simples
    data_venc = dados.get('data_vencimento')
    if data_venc:
        try:
            datetime.strptime(data_venc, '%Y-%m-%d')
        except ValueError:
            return jsonify({'erro': 'Data inválida. Use AAAA-MM-DD'}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO tarefas (titulo, descricao, status, data_vencimento) VALUES (?, ?, ?, ?)',
        (dados['titulo'], dados.get('descricao', ''), dados['status'], data_venc)
    )
    conn.commit()
    novo_id = cursor.lastrowid
    conn.close()

    # Retorna a tarefa criada com o ID gerado
    dados['id'] = novo_id
    return jsonify(dados), 201

# 4. Atualizar tarefa
@app.route('/tarefas/<int:id>', methods=['PUT'])
def atualizar_tarefa(id):
    dados = request.get_json()
    conn = get_db_connection()
    tarefa = conn.execute('SELECT * FROM tarefas WHERE id = ?', (id,)).fetchone()

    if tarefa is None:
        conn.close()
        return jsonify({'erro': 'Tarefa não encontrada'}), 404

    # Atualiza os campos ou mantém o antigo se não for enviado
    novo_titulo = dados.get('titulo', tarefa['titulo'])
    nova_descricao = dados.get('descricao', tarefa['descricao'])
    novo_status = dados.get('status', tarefa['status'])
    nova_data = dados.get('data_vencimento', tarefa['data_vencimento'])

    # Validações
    if novo_status not in ['pendente', 'realizando', 'concluída']:
        conn.close()
        return jsonify({'erro': 'Status inválido'}), 400

    if nova_data:
        try:
            datetime.strptime(nova_data, '%Y-%m-%d')
        except ValueError:
            conn.close()
            return jsonify({'erro': 'Data inválida. Use AAAA-MM-DD'}), 400

    conn.execute('''
        UPDATE tarefas SET titulo = ?, descricao = ?, status = ?, data_vencimento = ?
        WHERE id = ?
    ''', (novo_titulo, nova_descricao, novo_status, nova_data, id))
    conn.commit()
    conn.close()

    return jsonify({'mensagem': 'Tarefa atualizada com sucesso', 'id': id}), 200

# 5. Excluir tarefa
@app.route('/tarefas/<int:id>', methods=['DELETE'])
def deletar_tarefa(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM tarefas WHERE id = ?', (id,))
    conn.commit()
    
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({'erro': 'Tarefa não encontrada'}), 404
        
    conn.close()
    return jsonify({'mensagem': 'Tarefa removida com sucesso'}), 200

if __name__ == '__main__':
    app.run(debug=True)