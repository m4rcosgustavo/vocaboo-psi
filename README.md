# Vocaboo — Inglês Instrumental na Web (Recorte PSI)

Aplicação web desenvolvida para as disciplinas de **Programação de Sistemas para Internet (PSI)** e **Banco de Dados** do IFRN – Câmpus Caicó, integrada ao Projeto Integrador **Vocaboo**.

## Integrantes
- Heloisa Pereira Rodrigues de Oliveira
- Jullyane Sandra Oliveira de Moura Medeiros
- Marcos Gustavo da Silva Araújo
- Maria Luiza Suassuna de Medeiros

## Estrutura do Projeto
- `app.py`: Inicialização da aplicação Flask e configuração do banco SQLite.
- `models.py`: Modelos relacionais `Trilha` (1) e `Material` (N).
- `services/validacoes.py`: Funções de validação de entrada e regras de negócio.
- `routes/`: Controladores e rotas HTTP (`GET` e `POST`).
- `templates/`: Interfaces HTML utilizando Bootstrap 5.
- `seed.py`: Script para criação e população do banco com dados fictícios.
- `docs/`: Dossiê Técnico da Parte 1.

## Como Instalar e Executar

1. **Clonar o repositório:**
   ```bash
   git clone [https://github.com/m4rcosgustavo/vocaboo-psi.git](https://github.com/m4rcosgustavo/vocaboo-psi.git)
   cd vocaboo-psi