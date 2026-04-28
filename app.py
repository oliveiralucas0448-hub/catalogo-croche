from flask import Flask, render_template, jsonify, request, session, redirect, url_for
import sqlite3

app = Flask(__name__)
# Chave secreta obrigatória para usar o sistema de login (sessões)
app.secret_key = 'chave_super_secreta_e_segura' 

# A senha que você usará para entrar no painel
SENHA_ADMIN = 'admin123'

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

# --- ROTAS DE TELAS ---

@app.route('/')
def index():
    # Vitrine pública (sempre liberada)
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    # Tela de bloqueio com senha
    if request.method == 'POST':
        senha_digitada = request.form.get('senha')
        if senha_digitada == SENHA_ADMIN:
            session['logado'] = True
            return redirect(url_for('admin'))
        else:
            return render_template('login.html', erro="Senha incorreta. Tente novamente.")
    return render_template('login.html')

@app.route('/logout')
def logout():
    # Sai do sistema e tranca a porta
    session.pop('logado', None)
    return redirect(url_for('index'))

@app.route('/admin')
def admin():
    # Tela restrita (verifica se tem a chave/sessão)
    if 'logado' not in session:
        return redirect(url_for('login'))
    return render_template('admin.html')

# --- ROTAS DA API ---

@app.route('/api/produtos', methods=['GET'])
def listar_produtos():
    # Leitura é pública (para a vitrine funcionar)
    conn = conectar_db()
    produtos = conn.execute('SELECT * FROM produtos').fetchall()
    conn.close()
    return jsonify([dict(p) for p in produtos])

@app.route('/api/produtos', methods=['POST'])
def adicionar_produto():
    # Adicionar produto é restrito!
    if 'logado' not in session:
        return jsonify({"erro": "Acesso negado"}), 403
        
    dados = request.json
    with conectar_db() as conn:
        conn.execute('INSERT INTO produtos (nome, preco, categoria, imagem) VALUES (?, ?, ?, ?)',
                     (dados['nome'], dados['preco'], dados['categoria'], dados['imagem']))
        conn.commit()
    return jsonify({"mensagem": "Produto adicionado com sucesso!"}), 201

@app.route('/api/produtos/<int:id>', methods=['DELETE'])
def deletar_produto(id):
    # Deletar produto é restrito!
    if 'logado' not in session:
        return jsonify({"erro": "Acesso negado"}), 403
        
    with conectar_db() as conn:
        conn.execute('DELETE FROM produtos WHERE id = ?', (id,))
        conn.commit()
    return jsonify({"mensagem": "Produto removido!"}), 200

if __name__ == '__main__':
    init_db()
    app.run(debug=True)