# Vocaboo: Inglês Instrumental na Web — Projeto Integrador e Dossiê Técnico (PSI)

**Instituição:** Instituto Federal de Educação, Ciência e Tecnologia do Rio Grande do Norte (IFRN) – Câmpus Caicó  
**Disciplinas:** Programação de Sistemas para Internet (PSI) e Banco de Dados  
**Docentes / Orientação:** Prof. Thales Aguiar de Lima e Profa. Mirelly Karolinny de Melo Meireles  
**Repositório Oficial:** https://github.com/m4rcosgustavo/vocaboo-psi  
**Data de Entrega:** 18/12/2026  

---

## 1. Identificação e Equidade do Projeto

* **Integrantes do Grupo:**
  * Heloisa Pereira Rodrigues de Oliveira
  * Jullyane Sandra Oliveira de Moura Medeiros
  * Marcos Gustavo da Silva Araújo
  * Maria Luiza Suassuna de Medeiros
* **Status do Projeto (Recorte para Avaliação):** Projeto em andamento integrado ao Projeto Integrador (**Vocaboo**).
  * **O que já existia:** Fundamentação teórica sobre Inglês Instrumental (*English for Specific Purposes* – ESP), levantamento inicial do problema e concepção da plataforma.
  * **O que foi implementado no período (04/12 a 18/12/2026):** Módulo funcional persistente de **Gestão de Trilhas de Aprendizagem e Materiais Didáticos** em Python/Flask, modelagem relacional `1:N` em SQLite/SQLAlchemy, camada de validação de regras de negócio, interface responsiva (Landing Page e Painel Pedagógico) e este Dossiê Técnico.

---

## 2. Como Instalar, Popular o Banco e Executar (Requisito R5)

### Pré-requisitos
* Python 3.10 ou superior instalado
* Git

### Passo a Passo de Execução

1. **Clonar o repositório:**
   ```bash
   git clone https://github.com/m4rcosgustavo/vocaboo-psi.git
   cd vocaboo-psi
   ```

2. **Criar e ativar o ambiente virtual:**
   ```bash
   python -m venv venv

   # No Windows (PowerShell ou CMD):
   venv\Scripts\activate

   # No Linux / macOS:
   source venv/bin/activate
   ```

3. **Instalar as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Criar e popular o banco de dados com dados fictícios de demonstração:**
   ```bash
   python seed.py
   ```
   *(Este comando gera o arquivo `instance/vocaboo.db` com trilhas e materiais pré-cadastrados).*

5. **Iniciar o servidor web:**
   ```bash
   python app.py
   ```
   Acesse no navegador: **`http://127.0.0.1:5000`**

---

## 3. Problema, Público-Alvo, Escopo e Regras de Negócio

### 3.1. Problema e Público-Alvo
Estudantes do Ensino Médio e da Educação Profissional e Tecnológica (IFRN) frequentemente ingressam com lacunas na base da língua inglesa. Como documentações de software, manuais técnicos, artigos científicos e linguagens de programação utilizam majoritariamente o inglês, essa barreira dificulta o acompanhamento das disciplinas técnicas. O **Vocaboo** atende a esse público oferecendo conteúdos organizados segundo a abordagem de **Inglês Instrumental (ESP)**.

### 3.2. Escopo do Recorte Funcional
* **Entidade Auxiliar (`Trilhas`):** Cadastro e listagem das trilhas temáticas de aprendizagem por área técnica (ex.: *Informática*, *Eletrotécnica*, *Geral*).
* **Entidade Principal (`Materiais`):** CRUD completo (cadastrar, listar, editar e excluir) de materiais didáticos vinculados a uma trilha, acompanhado de busca por título, filtragem por trilha e painel de resumo quantitativo.

### 3.3. Regras de Negócio (RN)
* **RN01 — Obrigatoriedade de Vínculo com Trilha:** Todo material didático cadastrado deve pertencer obrigatoriamente a uma trilha de aprendizagem previamente registrada no banco de dados (integridade referencial).
* **RN02 — Unicidade e Não Nulidade de Campos:** Não é permitido cadastrar trilhas com nomes duplicados, nem gravar trilhas ou materiais com campos obrigatórios vazios ou preenchidos apenas com espaços em branco.
* **RN03 — Tempo Estimado Positivo:** O tempo estimado de estudo de qualquer material didático deve ser um número inteiro estritamente maior que zero (`tempo_estimado > 0`).

---

## 4. Modelagem dos Dados (DER e Modelo Relacional)

### 4.1. Diagrama Entidade-Relacionamento (DER)
Cardinalidade **1:N (um para muitos)**: uma **Trilha** possui zero ou vários **Materiais**, e cada **Material** pertence a uma única **Trilha**.

```text
+-----------------------------+               +-----------------------------------+
|           TRILHAS           |               |             MATERIAIS             |
+-----------------------------+               +-----------------------------------+
| PK  id_trilha : INTEGER     | 1           N | PK  id_material : INTEGER         |
|     nome_trilha : VARCHAR   |---------------<     titulo : VARCHAR              |
|     area_tecnica : VARCHAR  |               |     tipo_material : VARCHAR       |
+-----------------------------+               |     tempo_estimado : INTEGER      |
                                              |     nivel : VARCHAR               |
                                              | FK  id_trilha : INTEGER           |
                                              +-----------------------------------+
```

### 4.2. Modelo Relacional
* `trilhas (id_trilha, nome_trilha, area_tecnica)` — **PK:** `id_trilha`
* `materiais (id_material, titulo, tipo_material, tempo_estimado, nivel, id_trilha)` — **PK:** `id_material` | **FK:** `id_trilha` referencia `trilhas(id_trilha)`

---

## 5. Dicionário de Dados e Integridade

### Tabela 1: `trilhas` (Entidade Auxiliar)
| Campo | Tipo | Restrições | Justificativa Técnica e de Domínio |
| :--- | :--- | :--- | :--- |
| `id_trilha` | `INTEGER` | `PRIMARY KEY`, `AUTOINCREMENT` | Identificador numérico único gerado automaticamente para cada trilha. |
| `nome_trilha` | `VARCHAR(100)` | `NOT NULL`, `UNIQUE` | Nome da trilha; impede cadastros vazios ou duplicados (RN02). |
| `area_tecnica` | `VARCHAR(50)` | `NOT NULL` | Classifica o eixo tecnológico do curso (ex.: *Informática*, *Eletrotécnica*, *Geral*). |

### Tabela 2: `materiais` (Entidade Principal)
| Campo | Tipo | Restrições | Justificativa Técnica e de Domínio |
| :--- | :--- | :--- | :--- |
| `id_material` | `INTEGER` | `PRIMARY KEY`, `AUTOINCREMENT` | Identificador único de cada conteúdo didático cadastrado. |
| `titulo` | `VARCHAR(150)` | `NOT NULL` | Título exibido ao estudante; campo obrigatório para identificação. |
| `tipo_material` | `VARCHAR(30)` | `NOT NULL` | Define o formato pedagógico (*Texto Técnico*, *Glossário* ou *Exercício*). |
| `tempo_estimado` | `INTEGER` | `NOT NULL` | Duração estimada em minutos; validada na aplicação como inteiro `> 0` (RN03). |
| `nivel` | `VARCHAR(20)` | `NOT NULL` | Grau de proficiência (*Básico*, *Intermediário* ou *Técnico*). |
| `id_trilha` | `INTEGER` | `NOT NULL`, `FOREIGN KEY (trilhas.id_trilha)` | Garante integridade referencial no vínculo `1:N`, impedindo materiais órfãos (RN01). |

---

## 6. Explicação do Funcionamento da Aplicação

A aplicação adota separação de responsabilidades entre **modelos** (`models.py`), **regras de validação** (`services/validacoes.py`), **rotas/controladores** (`routes/`) e **templates** (`templates/`).

### 6.1. Percurso de uma Entrada Válida
1. **Formulário (`templates/materiais/form.html`):** O usuário acessa `/materiais/novo` via `GET`, seleciona uma trilha existente no campo `id_trilha` e preenche `titulo = "Cognatos na Computação"`, `tipo_material = "Texto Técnico"`, `tempo_estimado = "15"` e `nivel = "Básico"`.
2. **Rota (`routes/materiais_routes.py`):** Ao enviar via `POST`, a função `criar()` captura `request.form` e aciona a camada de validação.
3. **Função de Validação (`services/validacoes.py`):** `validar_dados_material(form)` remove espaços laterais com `.strip()`, converte `tempo_estimado` para `int`, valida `tempo > 0`, confirma a existência da `Trilha` e retorna `(True, dados_limpos)`.
4. **Banco de Dados (`models.py`):** A rota instancia `Material(**dados_limpos)`, executa `db.session.add()` e `db.session.commit()`, persistindo o registro na tabela `materiais`.
5. **Resposta HTTP:** Exibe mensagem de confirmação via `flash()` e redireciona para `/materiais`, listando o conteúdo com o nome da trilha associada.

### 6.2. Percurso de uma Entrada Inválida
1. **Formulário:** O usuário submete o formulário com `titulo = "     "` (apenas espaços), `tempo_estimado = "quinze"` (formato inválido) ou `tempo_estimado = "-5"` (violação da RN03).
2. **Rota e Função (`services/validacoes.py`):** `validar_dados_material(form)` identifica a string vazia após `.strip()` ou captura `ValueError` na conversão numérica, retornando `(False, mensagem_de_erro)`.
3. **Banco de Dados:** Nenhuma operação de escrita é executada, mantendo o banco íntegro.
4. **Resposta HTTP:** A rota registra o alerta via `flash(..., 'danger')` e re-renderiza `templates/materiais/form.html` preservando os valores digitados para correção.

---

## 7. Consultas SQL Comentadas

*(Representação das operações executadas pela camada ORM SQLAlchemy da aplicação).*

### 7.1. Consulta entre Tabelas Relacionadas (`INNER JOIN`)
```sql
-- Finalidade: Listar os materiais didáticos exibindo o nome e a área técnica da trilha
-- associada em vez de apenas o identificador numérico (id_trilha).
SELECT
    m.id_material,
    m.titulo,
    m.tipo_material,
    m.tempo_estimado,
    m.nivel,
    t.nome_trilha,
    t.area_tecnica
FROM materiais m
INNER JOIN trilhas t ON m.id_trilha = t.id_trilha
ORDER BY t.nome_trilha ASC, m.titulo ASC;
```
* **Resultado Esperado:** Retorna cada material acompanhado do nome legível e da área técnica da trilha vinculada.

### 7.2. Consulta de Resumo (`LEFT JOIN` + `GROUP BY` + `COUNT`)
```sql
-- Finalidade: Exibir no painel pedagógico a quantidade de materiais cadastrados por trilha
-- e a carga horária acumulada em minutos para cada trilha de aprendizagem.
SELECT
    t.nome_trilha,
    t.area_tecnica,
    COUNT(m.id_material) AS quantidade_materiais,
    COALESCE(SUM(m.tempo_estimado), 0) AS carga_horaria
FROM trilhas t
LEFT JOIN materiais m ON t.id_trilha = m.id_trilha
GROUP BY t.id_trilha, t.nome_trilha, t.area_tecnica;
```
* **Resultado Esperado:** Retorna todas as trilhas cadastradas com o total de materiais vinculados e a soma de minutos (exibindo `0` quando uma trilha ainda não possui materiais).

---

## 8. Registro de Casos de Teste e Rastreabilidade

### 8.1. Registro dos Casos de Teste
| ID | Operação | Entrada Fornecida | Resultado Esperado | Resultado Observado |
| :--- | :--- | :--- | :--- | :--- |
| **CT01** | Cadastro válido de material | Título: `"Falsos Cognatos"`, Tipo: `"Glossário"`, Tempo: `"15"`, Nível: `"Básico"`, Trilha: `"Inglês Instrumental para TI"` | Salva no banco e exibe na listagem com o nome da trilha. | Registro salvo com sucesso, exibido na tabela com badge da trilha e contabilizado no resumo. |
| **CT02** | Campo somente com espaços | Título: `"     "`, Tipo: `"Texto Técnico"`, Tempo: `"20"`, Trilha: `"Inglês Instrumental para TI"` | Bloqueia gravação e exibe mensagem de campo obrigatório. | Gravação bloqueada; exibido alerta vermelho informando que todos os campos são obrigatórios. |
| **CT03** | Conversão / formato inválido | Título: `"Verbos Modais"`, Tempo: `"quinze"`, Trilha: `"Inglês Instrumental para TI"` | Trata exceção `ValueError` e exibe alerta amigável. | Exibido alerta vermelho: *"Erro de formato: O tempo estimado deve ser um número inteiro (ex: 15)."* |
| **CT04** | Violação de regra de negócio (RN03) | Título: `"Leitura de Manual"`, Tempo: `"-5"` (ou `"0"`), Trilha: `"Inglês Instrumental para TI"` | Impede gravação e informa que o tempo deve ser maior que zero. | Exibido alerta vermelho: *"Regra de Negócio (RN03): O tempo estimado deve ser maior que zero."* |
| **CT05** | Filtro com e sem correspondência | 1ª busca: `"Cognatos"` / 2ª busca: `"TermoInexistente123"` | 1ª exibe o registro correspondente; 2ª informa ausência de resultados. | 1ª filtrou corretamente o material; 2ª exibiu mensagem *"Nenhum material encontrado."* |
| **CT06** | Edição e exclusão de material | Editar tempo de `"15"` para `"25"`; em seguida excluir o material. | Atualiza registro e resumo; após exclusão, remove e recalcula totais. | Tempo atualizado e refletido na carga horária; após exclusão, item removido e total recalculado. |
| **CT07** | Cadastro duplicado de trilha (RN02) | Nome da trilha: `"Inglês Instrumental para TI"` (já existente) | Impede duplicação e exibe mensagem de trilha já cadastrada. | Gravação bloqueada; exibido alerta: *"Regra de Negócio (RN02): Já existe uma trilha com esse nome."* |

### 8.2. Matriz de Rastreabilidade dos Requisitos
| Requisito | Descrição | Evidência no Repositório (Arquivos / Funções / Telas) | Estado |
| :--- | :--- | :--- | :--- |
| **R1** | Modelagem 1:N, PK/FK e população reproduzível | `models.py` (classes `Trilha` e `Material`), `seed.py` | Atendido |
| **R2** | CRUD da entidade principal, cadastro auxiliar, filtro e resumo | `routes/trilhas_routes.py`, `routes/materiais_routes.py`, `templates/materiais/listar.html`, `templates/trilhas/listar.html` | Atendido |
| **R3** | Validação de espaços, formato, regras de negócio e funções separadas | `services/validacoes.py` (`validar_dados_trilha`, `validar_dados_material`) | Atendido |
| **R4** | Separação modelos/rotas/templates, estética e uso de GET/POST | `app.py`, `models.py`, `services/`, `routes/`, `static/css/style.css`, `templates/` | Atendido |
| **R5** | Execução reproduzível e dados de demonstração | `README.md`, `requirements.txt`, `seed.py` | Atendido |

---

## 9. Limitações do Recorte e Contribuições dos Integrantes

### 9.1. Limitações
No recorte implementado para a avaliação de PSI, não foram contemplados o módulo de autenticação/login individual de estudantes, o teste de nivelamento adaptativo e o sistema de gamificação previstos no escopo amplo do Projeto Integrador, concentrando-se na gestão pedagógica e persistência das trilhas e materiais didáticos.

### 9.2. Contribuições dos Integrantes
* **Heloisa Pereira Rodrigues de Oliveira:** Levantamento de requisitos, definição das regras de negócio e elaboração do Dossiê Técnico.
* **Jullyane Sandra Oliveira de Moura Medeiros:** Modelagem conceitual e relacional (DER, Dicionário de Dados) e elaboração das consultas SQL.
* **Marcos Gustavo da Silva Araújo:** Desenvolvimento do back-end em Flask, rotas, validações, configuração do repositório GitHub e script `seed.py`.
* **Maria Luiza Suassuna de Medeiros:** Desenvolvimento da Landing Page, estilização (`static/css/style.css`), templates HTML e execução dos casos de teste.