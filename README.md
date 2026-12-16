# Vocaboo — Plataforma de Inglês Instrumental (ESP)

Aplicação web desenvolvida para as disciplinas de **Programação de Sistemas para Internet (PSI)** e **Banco de Dados** do **IFRN – Câmpus Caicó**, integrada ao Projeto Integrador **Vocaboo**.

* **Repositório Oficial:** https://github.com/m4rcosgustavo/vocaboo-psi
* **Documentação Técnica (Dossiê Parte 1):** [`docs/dossie_tecnico_parte1.md`](docs/dossie_tecnico_parte1.md)

## 1. Integrantes e Contribuições

| Integrante | Contribuições no Projeto |
| :--- | :--- |
| **Heloisa Pereira Rodrigues de Oliveira** | Levantamento de requisitos funcionais e não funcionais, definição das regras de negócio (RN01–RN03) e redação do Dossiê Técnico. |
| **Jullyane Sandra Oliveira de Moura Medeiros** | Modelagem conceitual e relacional (`1:N`), construção do DER, Dicionário de Dados e elaboração das consultas SQL comentadas. |
| **Marcos Gustavo da Silva Araújo** | Arquitetura back-end em Python/Flask, rotas CRUD (`routes/`), validações (`services/`), script `seed.py` e centralização dos envios no GitHub. |
| **Maria Luiza Suassuna de Medeiros** | Design da Landing Page, estilização responsiva (`static/css/style.css`), templates Jinja2 (`templates/`) e execução dos testes. |

> **Observação sobre o histórico de commits no GitHub:** Embora o projeto tenha sido desenvolvido de forma colaborativa por todos os integrantes listados acima, os envios (`push`) neste repositório foram concentrados na conta de **Marcos Gustavo da Silva Araújo** devido a problemas técnicos enfrentados pela equipe no repositório anterior utilizado inicialmente para o projeto.

## 2. Declaração de Uso de Inteligência Artificial

Em conformidade com as diretrizes da disciplina, informamos que ferramentas de Inteligência Artificial foram utilizadas exclusivamente como apoio pontual nas seguintes etapas:

* **Estilização (CSS):** Auxílio na criação e refinamento das regras de estilo e responsividade em `static/css/style.css`.
* **Revisão Textual:** Correção ortográfica e gramatical na redação do Dossiê Técnico (`dossie_tecnico_parte1.md`).
* **Formatação de Código:** Ajuste e correção de erros de indentação nos arquivos de código-fonte.

Toda a lógica de negócio, modelagem relacional, estrutura de rotas e testes foi compreendida, validada e adaptada pela equipe.

## 3. Estrutura do Repositório

```text
vocaboo-psi/
├── app.py                        # Inicialização do Flask, configuração do SQLite e rota da Landing Page
├── models.py                     # Modelos relacionais Trilha (1) e Material (N) via SQLAlchemy
├── seed.py                       # Script de inicialização e população do banco com dados fictícios
├── requirements.txt              # Dependências do projeto (Flask e Flask-SQLAlchemy)
├── README.md                     # Guia de instalação, execução, equipe e declaração de uso de IA
├── docs/
│   └── dossie_tecnico_parte1.md  # Dossiê Técnico completo da Parte 1 e registros de testes
├── services/
│   └── validacoes.py             # Funções isoladas de validação de entrada e regras de negócio
├── routes/
│   ├── trilhas_routes.py         # Rotas de listagem e cadastro da entidade auxiliar (Trilhas)
│   └── materiais_routes.py       # Rotas CRUD completo, busca, filtro e resumo (Materiais)
├── static/
│   └── css/
│       └── style.css             # Folha de estilos customizada (Dark Mode & Glassmorphism)
└── templates/
    ├── base.html                 # Estrutura base, SEO, cabeçalho e rodapé
    ├── index.html                # Landing Page institucional e apresentação do sistema
    ├── trilhas/
    │   └── listar.html           # Cadastro e listagem de Trilhas de Aprendizagem
    └── materiais/
        ├── listar.html           # Listagem, filtro, busca e resumo quantitativo por trilha
        └── form.html             # Formulário de criação e edição de Materiais Didáticos
```

## 4. Instalação, Criação/População do Banco e Execução

### Pré-requisitos
* **Python 3.10+** instalado
* **Git** instalado

### Passo 1 — Clonar o repositório
```bash
git clone https://github.com/m4rcosgustavo/vocaboo-psi.git
cd vocaboo-psi
```

### Passo 2 — Criar e ativar o ambiente virtual (`venv`)
```bash
python -m venv venv

# No Windows (PowerShell ou CMD):
venv\Scripts\activate

# No Linux / macOS:
source venv/bin/activate
```

### Passo 3 — Instalar as dependências
```bash
pip install -r requirements.txt
```

### Passo 4 — Criar e popular o banco de dados (`seed.py`)
Execute o script de inicialização para gerar o banco SQLite (`instance/vocaboo.db`) e inserir automaticamente as trilhas e materiais fictícios de demonstração:

```bash
python seed.py
```

Saída esperada no terminal:
```text
Banco vocaboo.db criado e populado com sucesso!
```

### Passo 5 — Executar a aplicação
```bash
python app.py
```

Abra o navegador e acesse: **`http://127.0.0.1:5000`**