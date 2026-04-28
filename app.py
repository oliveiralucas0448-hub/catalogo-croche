from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)

# Função para conectar ao banco de dados
def conectar_db():
    conn = sqlite3.connect('banco.db')
    conn.row_factory = sqlite3.Row
    return conn

# Cria a tabela e insere dados de teste se o banco estiver vazio
def init_db():
    with conectar_db() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                preco REAL NOT NULL,
                categoria TEXT,
                imagem TEXT
            )
        ''')
        if not conn.execute('SELECT * FROM produtos').fetchone():
            produtos = [
                ('Tapete Oval', 89.90, 'Decoração', 'https://via.placeholder.com/300x200?text=Tapete'),
                ('Ursinho Amigurumi', 89.90, 'Brinquedos', 'https://via.placeholder.com/300x200?text=Ursinho'),
                ('Cesto Organizador', 79.90, 'Utilidades', 'https://via.placeholder.com/300x200?text=Cesto')
            ]
            conn.executemany('INSERT INTO produtos (nome, preco, categoria, imagem) VALUES (?, ?, ?, ?)', produtos)
            conn.commit()

# --- ROTAS DAS TELAS (FRONT-END) ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/admin')
def admin():
    return render_template('admin.html')

# --- ROTAS DA API (COMUNICAÇÃO COM O BANCO) ---

@app.route('/api/produtos', methods=['GET'])
def listar_produtos():
    conn = conectar_db()
    produtos = conn.execute('SELECT * FROM produtos').fetchall()
    conn.close()
    return jsonify([dict(p) for p in produtos])

@app.route('/api/produtos', methods=['POST'])
def adicionar_produto():
    dados = request.json
    with conectar_db() as conn:
        conn.execute('INSERT INTO produtos (nome, preco, categoria, imagem) VALUES (?, ?, ?, ?)',
                     (dados['nome'], dados['preco'], dados['categoria'], dados['imagem']))
        conn.commit()
    return jsonify({"mensagem": "Produto adicionado com sucesso!"}), 201

@app.route('/api/produtos/<int:id>', methods=['DELETE'])
def deletar_produto(id):
    with conectar_db() as conn:
        conn.execute('DELETE FROM produtos WHERE id = ?', (id,))
        conn.commit()
    return jsonify({"mensagem": "Produto removido!"}), 200

if __name__ == '__main__':
    init_db()
    app.run(debug=True)