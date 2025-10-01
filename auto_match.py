from flask import Flask, render_template, request, redirect, url_for, send_from_directory

import os
import sqlite3
from werkzeug.utils import secure_filename


app = Flask(__name__)

# === AJUSTE ROBUSTO DO CAMINHO DE UPLOAD ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


# === BANCO DE DADOS ===
def init_db():
    conn = sqlite3.connect('database/carros.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS carros (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT,
                    modelo TEXT,
                    ano INTEGER,
                    valor REAL,
                    descricao TEXT,
                    imagem TEXT
                )''')




    c.execute('''CREATE TABLE IF NOT EXISTS interesses (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nome TEXT,
                        email TEXT,
                        telefone TEXT,
                        cidade TEXT,
                        estado TEXT,
                        marca TEXT,
                        modelo TEXT,
                        ano_modelo TEXT,
                        valor REAL,
                        descricao TEXT,
                        aceita_diferenca TEXT,
                        valor_diferenca REAL,
                        desejo_1 TEXT,
                        desejo_2 TEXT,
                        desejo_3 TEXT
                    )''')

    conn.commit()
    conn.close()


# === ROTAS ===
@app.route('/')
def index():
    conn = sqlite3.connect('database/carros.db')
    c = conn.cursor()
    c.execute("SELECT * FROM carros")
    carros = c.fetchall()
    conn.close()
    return render_template('index.html', carros=carros)

@app.route('/cadastro', methods=['GET', 'POST'])


def cadastro():
    if request.method == 'POST':
        nome = request.form['nome']
        modelo = request.form['modelo']
        ano = request.form['ano']
        valor = request.form['valor']
        descricao = request.form['descricao']

        imagem = request.files['imagem']
  
        if imagem and imagem.filename != '':
            filename = secure_filename(imagem.filename)
            caminho = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            imagem.save(caminho)

        else:
            filename = ''
        print(f"Imagem salva em: {caminho}")  # Ex: .../static/uploads/nome.jpg
        conn = sqlite3.connect('database/carros.db')
        c = conn.cursor()
        c.execute("INSERT INTO carros (nome, modelo, ano, valor, descricao, imagem) VALUES (?, ?, ?, ?, ?, ?)",
                  (nome, modelo, ano, valor, descricao, filename))
        conn.commit()
        conn.close()

        return redirect(url_for('index'))

    return render_template('cadastro_carro.html')

@app.route('/interesse', methods=['GET', 'POST'])
def interesse():
    conn = sqlite3.connect('database/carros.db')
    c = conn.cursor()
    c.execute("SELECT * FROM carros")
    carros = c.fetchall()

    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        telefone = request.form['telefone']
        cidade = request.form['cidade']
        estado = request.form['estado']
        marca = request.form['marca']
        modelo = request.form['modelo']
        ano_modelo = request.form['ano_modelo']
        valor = request.form['valor']
        descricao = request.form['descricao']
        aceita_diferenca = request.form['aceita_diferenca']
        valor_diferenca = request.form['valor_diferenca']
        desejo_1 = request.form['desejo_1']
        desejo_2 = request.form['desejo_2']
        desejo_3 = request.form['desejo_3']

        c.execute('''INSERT INTO interesses 
                     (nome, email, telefone, cidade, estado, marca, modelo, ano_modelo, valor, descricao, 
                      aceita_diferenca, valor_diferenca, desejo_1, desejo_2, desejo_3) 
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                  (nome, email, telefone, cidade, estado, marca, modelo, ano_modelo, valor, descricao,
                   aceita_diferenca, valor_diferenca, desejo_1, desejo_2, desejo_3))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    conn = sqlite3.connect('database/carros.db')
    c = conn.cursor()
    c.execute("SELECT * FROM carros")
    carros = c.fetchall()
    conn.close()
    return render_template('cadastro_interesse.html', carros=carros)





# === INICIALIZAR ===
if __name__ == '__main__':
    os.makedirs('database', exist_ok=True)
    init_db()
    app.run(debug=True)

