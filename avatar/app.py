from flask import Flask, jsonify, send_from_directory
import requests
import random
from flask_cors import CORS
import webbrowser
import threading
import time
import os

app = Flask(__name__)
CORS(app)

# Função para gerar uma pequena história fictícia
def gerar_historia(nome, pais, genero):
    historias = [
        f"{nome} cresceu em {pais} e sempre sonhou em viajar pelo mundo.",
        f"Desde pequeno(a), {nome} adorava aventuras e descobertas em {pais}.",
        f"Com um espírito curioso, {nome} tornou-se referência em sua comunidade em {pais}.",
        f"Apaixonado(a) por tecnologia, {nome} fundou uma startup inovadora em {pais}.",
        f"{nome} é conhecido(a) por sua generosidade e grandes feitos em {pais}."
    ]
    return random.choice(historias)

@app.route('/perfil')
def perfil():
    # Buscar dados aleatórios do Random User API
    user_resp = requests.get('https://randomuser.me/api/?nat=us,br,fr,es,de')
    user_data = user_resp.json()['results'][0]
    nome = f"{user_data['name']['first']} {user_data['name']['last']}"
    pais = user_data['location']['country']
    genero = user_data['gender']

    # Gerar avatar Dicebear (estilo 'adventurer')
    seed = nome.replace(' ', '')
    avatar_url = f"https://api.dicebear.com/7.x/adventurer/svg?seed={seed}"

    # Gerar história fictícia
    historia = gerar_historia(nome, pais, genero)

    # Gerar níveis aleatórios com probabilidades específicas
    habilidades = [1]*40 + [2]*30 + [3]*20 + [4]*8 + [5]*2
    nivel_habilidade = random.choice(habilidades)
    nivel_poder = random.randint(1, 1000)

    return jsonify({
        'nome': nome,
        'pais': pais,
        'genero': genero,
        'avatar_url': avatar_url,
        'historia': historia,
        'nivel_habilidade': nivel_habilidade,
        'nivel_poder': nivel_poder
    })

@app.route('/')
def home():
    return '''
    <h1>API de Avatar Aleatório</h1>
    <p>Bem-vindo! Use a rota <code>/perfil</code> para obter um perfil aleatório com avatar, nome e história fictícia.</p>
    <p>Exemplo: <a href="/perfil">/perfil</a></p>
    <p><a href="/baralho">Jogar Baralho</a></p>
    '''

@app.route('/baralho')
def baralho():
    return send_from_directory('.', 'baralho.html')

def open_browser():
    """Função para abrir o navegador após um pequeno delay"""
    time.sleep(1.5)  # Aguarda 1.5 segundos para o servidor inicializar
    webbrowser.open('http://localhost:5000/baralho')

if __name__ == '__main__':
    # Inicia uma thread para abrir o navegador
    threading.Thread(target=open_browser).start()
    app.run(debug=True) 