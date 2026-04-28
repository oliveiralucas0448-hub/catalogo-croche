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
                ('Bolsa de Crochê Elegance', 120.00, 'Bolsas', 'https://via.placeholder.com/150'),
                ('Amigurumi Polvo', 45.00, 'Brinquedos', 'https://via.placeholder.com/150'),
                ('Sousplat Algodão (Par)', 60.00, 'Decoração', 'https://via.placeholder.com/150')
            ]
            conn.executemany('INSERT INTO produtos (nome, preco, categoria, imagem) VALUES (?, ?, ?, ?)', produtos)
            conn.commit()

# --- ROTAS DAS TELAS (FRONT-END) ---

@app.route('/')
def index():
    # Tela da loja para o cliente
    return render_template('index.html')

@app.route('/admin')
def admin():
    # Tela do painel de administração
    return render_template('admin.html')

# --- ROTAS DA API (COMUNICAÇÃO COM O BANCO) ---

@app.route('/api/produtos', methods=['GET'])
def listar_produtos():
    # Retorna todos os produtos (Usado na loja e no admin)
    conn = conectar_db()
    produtos = conn.execute('SELECT * FROM produtos').fetchall()
    conn.close()
    return jsonify([dict(p) for p in produtos])

@app.route('/api/produtos', methods=['POST'])
def adicionar_produto():
    # Recebe os dados do painel admin e salva no banco
    dados = request.json
    with conectar_db() as conn:
        conn.execute('INSERT INTO produtos (nome, preco, categoria, imagem) VALUES (?, ?, ?, ?)',
                     (dados['nome'], dados['preco'], dados['categoria'], dados['imagem']))
        conn.commit()
    return jsonify({"mensagem": "Produto adicionado com sucesso!"}), 201

@app.route('/api/produtos/<int:id>', methods=['DELETE'])
def deletar_produto(id):
    # Deleta um produto do banco pelo ID
    with conectar_db() as conn:
        conn.execute('DELETE FROM produtos WHERE id = ?', (id,))
        conn.commit()
    return jsonify({"mensagem": "Produto removido!"}), 200

if __name__ == '__main__':
    init_db()
    app.run(debug=True)