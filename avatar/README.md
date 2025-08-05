# App de Avatar Aleatório

Este é um backend simples em Flask que gera perfis aleatórios com avatar, nome, país e uma pequena história fictícia.

## Como rodar

### Windows (PowerShell/CMD)

1. Crie e ative o ambiente virtual:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Rode o servidor Flask:
   ```bash
   python app.py
   ```

### Linux/Mac

1. Crie e ative o ambiente virtual:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Rode o servidor Flask:
   ```bash
   python app.py
   ```

## Endpoint

- `GET /perfil` — Retorna um JSON com nome, país, gênero, URL do avatar e uma história fictícia.

## APIs utilizadas
- [Random User API](https://randomuser.me/)
- [Dicebear Avatars](https://www.dicebear.com/) 