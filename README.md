# Sistema de Gerenciamento de Biblioteca

## Descrição

O Sistema de Gerenciamento de Biblioteca é uma aplicação web desenvolvida com o framework Django e o banco de dados SQLite3. O sistema permite realizar o gerenciamento básico de um acervo de livros, possibilitando o cadastro, a listagem e a exclusão de livros.

Cada livro é associado a um autor e a uma categoria, garantindo uma organização simples e eficiente das informações.

Este projeto foi desenvolvido como atividade da disciplina de Projeto Integrador I.

---

## Funcionalidades

- Cadastro de livros;
- Listagem de todos os livros cadastrados;
- Exclusão de livros;
- Cadastro de autores e categorias pelo painel administrativo do Django;
- Interface responsiva desenvolvida com Bootstrap.

---

## Tecnologias Utilizadas

- Python 3.13
- Django 5.x
- SQLite3
- HTML5
- CSS3
- Bootstrap 5

---

## Pré-requisitos

Antes de executar o projeto, é necessário possuir instalado:

- Python 3.13 ou superior
- Pip (gerenciador de pacotes do Python)
- Git (opcional, para clonar o repositório)

---

## Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git
```

### 2. Entre na pasta do projeto

```bash
cd NOME-DO-REPOSITORIO
```

### 3. Crie um ambiente virtual

**Windows**

```bash
python -m venv venv
```

### 4. Ative o ambiente virtual

**Windows (PowerShell)**

```bash
.\venv\Scripts\Activate.ps1
```

**Windows (Prompt de Comando)**

```bash
venv\Scripts\activate
```

### 5. Instale as dependências

```bash
pip install django
```

Ou, caso exista o arquivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

---

## Banco de Dados

Execute as migrações para criar o banco SQLite.

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

---

## Criar um Superusuário

Para acessar o painel administrativo do Django:

```bash
python manage.py createsuperuser
```

Informe:

- Nome de usuário
- E-mail
- Senha

---

## Executando o Sistema

Inicie o servidor com:

```bash
python manage.py runserver
```

Depois acesse no navegador:

```
http://127.0.0.1:8000/
```

Painel administrativo:

```
http://127.0.0.1:8000/admin/
```

---

## Estrutura do Projeto

```
ProjetoIntegradorI/
│
├── biblioteca/
├── livros/
├── venv/
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

---

## Desenvolvido por

Douglas Amim Barbosa Maranhão

Projeto desenvolvido para fins acadêmicos na disciplina de Projeto Integrador I.
