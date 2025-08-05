# Avatar-Game

Um jogo estratégico de cartas com avatares únicos desenvolvido em Python com Flask e HTML/CSS/JavaScript.

## 🎮 Sobre o Jogo

Avatar-Game é um jogo de cartas onde jogadores escolhem avatares únicos e competem em rodadas estratégicas. Cada avatar possui habilidades e poderes diferentes, e a pontuação é calculada multiplicando esses valores.

### Características Principais

- **Multiplayer**: Suporte para 2 a 4 jogadores
- **Cartas Dinâmicas**: 1 a 10 cartas por jogador
- **Sistema de Pontuação**: Baseado na posição de cada rodada
- **Interface Moderna**: Design responsivo e intuitivo
- **Avatares Únicos**: Gerados dinamicamente via API

## 🚀 Como Jogar

1. **Seleção de Jogadores**: Escolha entre 2 a 4 jogadores
2. **Configuração de Cartas**: Defina quantas cartas cada jogador terá (1-10)
3. **Seleção de Avatares**: Cada jogador escolhe seus avatares únicos
4. **Rodadas Competitivas**: Jogadores escolhem cartas para cada rodada
5. **Pontuação**: Sistema baseado na posição (1º, 2º, 3º, 4º lugar)

### Regras do Jogo

- **4 rodadas** - uma para cada carta
- Cada jogador escolhe uma carta por rodada
- Pontuação = Habilidade × Poder
- Maior pontuação vence a rodada
- Cartas usadas não podem ser escolhidas novamente

### Sistema de Pontuação

- **1º lugar**: 3 pontos (4 jogadores) / 2 pontos (3 jogadores) / 1 ponto (2 jogadores)
- **2º lugar**: 2 pontos (4 jogadores) / 1 ponto (3 jogadores) / 0 pontos (2 jogadores)
- **3º lugar**: 1 ponto (4 jogadores) / 0 pontos (3 jogadores)
- **4º lugar**: 0 pontos (4 jogadores)

## 🛠️ Instalação

### Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes Python)

### Passos para Instalação

1. **Clone o repositório**
   ```bash
   git clone https://github.com/seu-usuario/Avatar-Game.git
   cd Avatar-Game
   ```

2. **Crie um ambiente virtual**
   ```bash
   python -m venv venv
   ```

3. **Ative o ambiente virtual**
   
   **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   **Linux/Mac:**
   ```bash
   source venv/bin/activate
   ```

4. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 Como Executar

1. **Ative o ambiente virtual** (se ainda não estiver ativo)
2. **Execute o servidor Flask**
   ```bash
   python avatar/app.py
   ```
3. **Abra o navegador** e acesse: `http://127.0.0.1:5000`
4. **Ou abra diretamente o arquivo HTML**: `avatar/baralho.html`

## 📁 Estrutura do Projeto

```
Avatar-Game/
├── avatar/
│   ├── app.py              # Servidor Flask
│   ├── baralho.html        # Interface principal do jogo
│   └── frontend.html       # Interface alternativa
├── venv/                   # Ambiente virtual Python
├── requirements.txt         # Dependências do projeto
├── .gitignore              # Arquivos ignorados pelo Git
└── README.md              # Este arquivo
```

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **APIs**: Random User Generator API
- **Design**: CSS Grid, Flexbox, Gradientes

## 🤝 Contribuindo

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 👨‍💻 Autor

Seu Nome - [seu-email@exemplo.com](mailto:seu-email@exemplo.com)

## 🙏 Agradecimentos

- Random User Generator API por fornecer os avatares
- Comunidade Flask por criar um framework incrível
- Todos os contribuidores que ajudaram no desenvolvimento

---

⭐ Se este projeto te ajudou, considere dar uma estrela no repositório! 
