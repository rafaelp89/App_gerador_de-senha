# 🔐 Gerador de Senha

Aplicação web para gerar senhas aleatórias e seguras com opções personalizáveis.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Django](https://img.shields.io/badge/Django-5.2.6-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📋 Sobre o Projeto

Este é um app baseado na web gerador de senhas desenvolvido com Django que permite aos usuários criar senhas aleatórias de forma rápida e segura. O usuário pode personalizar o tamanho da senha e escolher se deseja incluir caracteres especiais.

## ✨ Funcionalidades

- ✅ Geração de senhas aleatórias
- ✅ Escolha da quantidade de caracteres (1 a 50)
- ✅ Opção de incluir caracteres especiais
- ✅ Copiar senha com um clique
- ✅ Interface intuitiva e responsiva

## 🚀 Tecnologias Utilizadas

- **Python 3.8+**
- **Django 5.2.6**
- **HTML5**
- **CSS3**
- **JavaScript**

## 📦 Instalação

### Pré-requisitos

- Python 3.8 ou superior instalado
- pip (gerenciador de pacotes do Python)

### Passo a passo

1. **Clone o repositório**
```bash
git clone https://github.com/rafaelp89/App_gerador_de-senha.git
cd gerador-senha
```

2. **Crie um ambiente virtual**
```bash
python -m venv venv
```

3. **Ative o ambiente virtual**

No Windows:
```bash
venv\Scripts\activate
```

No Linux/Mac:
```bash
source venv/bin/activate
```

4. **Instale as dependências**
```bash
pip install django
```

5. **Execute as migrações**
```bash
cd gerador_senha
python manage.py migrate
```

6. **Inicie o servidor**
```bash
python manage.py runserver
```

7. **Acesse a aplicação**

Abra seu navegador e acesse: `http://127.0.0.1:8000/`

## 🎯 Como Usar

1. Ajuste a quantidade de caracteres usando os botões **+** e **-**
2. Marque a opção **"Incluir caracteres especiais"** se desejar símbolos na senha
3. Clique em **"GERAR SENHA"**
4. Clique no ícone 📋 para copiar a senha gerada

## 📂 Estrutura do Projeto

```
gerador_senha/
├── gerador/
│   ├── templates/
│   │   └── gerador/
│   │       └── index.html
│   ├── views.py
│   ├── urls.py
│   └── ...
├── gerador_senha/
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── manage.py
└── README.md
```

## 🖼️ Screenshot

### Tela Inicial
![Tela Inicial](images/01.png)

### Gerando Senha
![Senha Gerada](images/02.png)

### Com Caracteres Especiais
![Com Especiais](images/03.png)

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues e pull requests.

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👨‍💻 Desenvolvedor

**Rafael Pereira.** <a href="https://www.linkedin.com/in/rafael-pereira-9306a4107">Linkedin</a>

---

⭐ Se este projeto te ajudou, considere dar uma estrela no repositório!