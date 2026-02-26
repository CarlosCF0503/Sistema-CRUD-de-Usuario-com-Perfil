# CRUD de Usuário com Perfil - FastAPI

Para informações detalhadas sobre rotas, arquitetura e dados exatos de cada endpoint da API, consulte a **documentação em PDF** fornecida junto com o link deste repositório.

## ⚙️ Pré-requisitos

Antes de começar, certifique-se de ter instalado em sua máquina:
* **Python** (v3.9 ou superior - certifique-se de marcar "Add Python to PATH" na instalação)
* **MySQL** (rodando localmente, geralmente na porta 3306)
* **Postman** ou Insomnia (para testar as requisições da API)
* **Git**

## 🚀 Como rodar o projeto localmente

Siga o passo a passo abaixo para executar a aplicação e testá-la:

### 1. Clone o repositório

``bash
git clone [https://github.com/CarlosCF0503/CRUD-de-Usuario-com-Perfil---FastAPI.git](https://github.com/CarlosCF0503/CRUD-de-Usuario-com-Perfil---FastAPI.git)
cd CRUD-de-Usuario-com-Perfil---FastAPI
2. Instale as dependências
Abra o terminal na pasta do projeto e execute:

Bash
pip install fastapi "uvicorn[standard]" sqlalchemy mysql-connector-python "pydantic[email]"
3. Configure a Conexão com o Banco de Dados
Abra o arquivo database.py e localize a variável de conexão com o seu banco de dados MySQL local. Exemplo:

Python
SQLALCHEMY_DATABASE_URL = "mysql+mysqlconnector://root:root@localhost/db_api_2026"
(Lembre-se de substituir root:root pelo seu usuário e senha reais do MySQL, caso sejam diferentes).

4. Sincronize o Banco de Dados
Diferente de outras ferramentas, não é necessário rodar comandos manuais de migração. O SQLAlchemy está configurado para sincronizar os modelos e criar as tabelas automaticamente no banco de dados assim que o servidor for iniciado pela primeira vez.

5. Inicie o Servidor
Para rodar a API em modo de desenvolvimento (com auto-reload), execute:

Bash
python -m uvicorn main:app --reload
Após rodar o comando, o terminal deverá exibir a mensagem: Application startup complete e indicar que o servidor está rodando na porta 8000.

🧪 Como testar a API no Postman
Com o servidor rodando no seu terminal, abra o aplicativo do Postman para simular o front-end e testar as rotas:

Clique em New > HTTP Request.

Na barra de endereço, digite a URL base da API: http://localhost:8000/api/usuarios (adicione /ID_AQUI no final para rotas específicas de um usuário).

No botão dropdown ao lado da URL, escolha o Método HTTP correspondente (GET, POST, PUT ou DELETE).

Para rotas de Criação (POST) e Atualização (PUT):

Logo abaixo da URL, clique na aba Body.

Selecione a opção raw.

No menu dropdown que aparecer (geralmente escrito Text), mude para JSON.

Escreva o objeto JSON com os dados do usuário (conforme especificado no PDF de documentação).

Clique no botão azul Send para enviar a requisição e veja a resposta do banco de dados na parte inferior da tela.
