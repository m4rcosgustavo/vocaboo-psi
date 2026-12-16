# Dossiê Técnico (Parte 1) — Vocaboo: Inglês Instrumental na Web

**Instituição:** Instituto Federal de Educação, Ciência e Tecnologia do Rio Grande do Norte (IFRN) – Câmpus Caicó  
**Disciplinas:** Programação de Sistemas para Internet (PSI) e Banco de Dados  
**Docentes:** Prof. Thales Aguiar de Lima e Profa. Mirelly Karolinny de Melo Meireles  
**Repositório:** https://github.com/m4rcosgustavo/vocaboo-psi  
**Data:** 18/12/2026  

---

## 1. Identificação do Grupo e Recorte do Projeto

* **Integrantes:**
  * Heloisa Pereira Rodrigues de Oliveira
  * Jullyane Sandra Oliveira de Moura Medeiros
  * Marcos Gustavo da Silva Araújo
  * Maria Luiza Suassuna de Medeiros
* **Observação sobre o Versionamento (Git/GitHub):** O desenvolvimento do projeto contou com a participação ativa de todos os integrantes na definição de requisitos, modelagem, código, interface e documentação. Contudo, os commits e o envio (`push`) final neste repositório foram realizados exclusivamente pela conta de **Marcos Gustavo da Silva Araújo** em razão de problemas técnicos ocorridos no repositório antigo utilizado inicialmente pelo grupo.
* **Status do Projeto:** Projeto em andamento integrado ao Projeto Integrador (**Vocaboo**).
  * **Base pré-existente:** Pesquisa bibliográfica sobre Inglês Instrumental (*English for Specific Purposes* – ESP), definição do problema e proposta pedagógica.
  * **Implementado para a avaliação (04/12 a 18/12/2026):** Módulo funcional persistente com relacionamento `1:N` entre **Trilhas de Aprendizagem** (entidade auxiliar) e **Materiais Didáticos** (entidade principal), CRUD completo, busca/filtro, resumo quantitativo, validação de regras de negócio, Landing Page e este Dossiê Técnico.

---

## 2. Problema, Público-Alvo, Escopo e Regras de Negócio

### 2.1. Problema e Público-Alvo
Estudantes do Ensino Médio e dos cursos técnicos do IFRN frequentemente enfrentam dificuldades ao ler documentações técnicas, manuais de equipamentos, mensagens de erro e artigos científicos em inglês. O **Vocaboo** atende a esse público organizando conteúdos didáticos direcionados ao **Inglês Instrumental (ESP)** por eixo tecnológico.

### 2.2. Escopo Funcional
* **Entidade Auxiliar (`Trilhas`):** Cadastro e listagem de trilhas de aprendizagem classificadas por área técnica.
* **Entidade Principal (`Materiais`):** Cadastro, listagem (exibindo o nome da trilha vinculada), edição e exclusão de materiais didáticos, além de busca por título, filtro por trilha e resumo agregado por trilha.

### 2.3. Regras de Negócio (RN)
* **RN01 — Vínculo Obrigatório:** Todo material didático deve estar associado a uma trilha de aprendizagem válida cadastrada no banco de dados.
* **RN02 — Unicidade e Obrigatoriedade:** Não são permitidos cadastros com campos obrigatórios vazios ou preenchidos apenas com espaços, nem trilhas com nomes duplicados.
* **RN03 — Duração Positiva:** O tempo estimado de estudo de um material deve ser um número inteiro estritamente maior que zero (`tempo_estimado > 0`).

---

## 3. Modelagem de Dados (DER e Modelo Relacional)

### 3.1. Diagrama Entidade-Relacionamento (DER)
Relacionamento **1:N**: uma **Trilha** agrupa zero ou vários **Materiais**, e cada **Material** pertence a exatamente uma **Trilha**.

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

### 3.2. Modelo Relacional
* `trilhas (id_trilha, nome_trilha, area_tecnica)` — **PK:** `id_trilha`
* `materiais (id_material, titulo, tipo_material, tempo_estimado, nivel, id_trilha)` — **PK:** `id_material` | **FK:** `id_trilha` referencia `trilhas(id_trilha)`

---

## 4. Dicionário de Dados e Integridade

### Tabela 1: `trilhas`
| Campo | Tipo | Restrições | Justificativa |
| :--- | :--- | :--- | :--- |
| `id_trilha` | `INTEGER` | `PRIMARY KEY`, `AUTOINCREMENT` | Chave primária numérica gerada automaticamente pelo SGBD. |
| `nome_trilha` | `VARCHAR(100)` | `NOT NULL`, `UNIQUE` | Identifica a trilha e impede nomes duplicados ou nulos (RN02). |
| `area_tecnica` | `VARCHAR(50)` | `NOT NULL` | Indica o eixo técnico do curso (ex.: *Informática*, *Eletrotécnica*). |

### Tabela 2: `materiais`
| Campo | Tipo | Restrições | Justificativa |
| :--- | :--- | :--- | :--- |
| `id_material` | `INTEGER` | `PRIMARY KEY`, `AUTOINCREMENT` | Chave primária única de cada material didático. |
| `titulo` | `VARCHAR(150)` | `NOT NULL` | Título do conteúdo exibido na listagem; preenchimento obrigatório. |
| `tipo_material` | `VARCHAR(30)` | `NOT NULL` | Classifica o formato (*Texto Técnico*, *Glossário* ou *Exercício*). |
| `tempo_estimado` | `INTEGER` | `NOT NULL` | Tempo de estudo em minutos; validado como inteiro `> 0` (RN03). |
| `nivel` | `VARCHAR(20)` | `NOT NULL` | Nível de proficiência (*Básico*, *Intermediário* ou *Técnico*). |
| `id_trilha` | `INTEGER` | `NOT NULL`, `FOREIGN KEY` | Garante integridade referencial com `trilhas.id_trilha` (RN01). |

---

## 5. Explicação do Funcionamento da Aplicação

### 5.1. Percurso de uma Entrada Válida
1. **Formulário (`templates/materiais/form.html`):** O usuário preenche os campos e seleciona uma trilha existente no `<select name="id_trilha">`, enviando via `POST` para `/materiais/novo`.
2. **Rota (`routes/materiais_routes.py`):** A rota `criar()` recebe `request.form` e chama `validar_dados_material(request.form)`.
3. **Validação (`services/validacoes.py`):** A função aplica `.strip()` nos textos, converte `tempo_estimado` para `int`, verifica `tempo > 0` e confirma a existência da trilha, retornando `(True, dicionario_validado)`.
4. **Persistência (`models.py`):** O objeto `Material` é adicionado à sessão (`db.session.add()`) e confirmado (`db.session.commit()`), gravando no arquivo SQLite.
5. **Resposta HTTP:** A aplicação exibe mensagem de sucesso (`flash`) e redireciona (`redirect`) para `/materiais`, onde o item aparece com o nome da trilha.

### 5.2. Percurso de uma Entrada Inválida
1. **Formulário:** O usuário envia um título composto apenas por espaços (`"   "`), um texto no campo de tempo (`"quinze"`) ou um valor negativo (`"-5"`).
2. **Rota e Validação (`services/validacoes.py`):** A função detecta o campo vazio após `.strip()`, captura `ValueError` no `try/except` ou identifica violação da RN03, retornando `(False, mensagem_erro)`.
3. **Banco de Dados:** Nenhuma alteração é enviada ao banco, preservando a consistência dos dados.
4. **Resposta HTTP:** A rota exibe o alerta de erro (`flash(..., 'danger')`) e re-renderiza o formulário mantendo os dados informados.

---

## 6. Consultas SQL Comentadas

### 6.1. Listagem com Relacionamento (`INNER JOIN`)
```sql
-- Objetivo: Exibir todos os materiais didáticos substituindo o id_trilha pelo nome
-- legível da trilha e sua área técnica correspondente.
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
* **Resultado Esperado:** Lista completa de materiais com o nome e a área técnica da trilha associada.

### 6.2. Resumo Quantitativo por Trilha (`LEFT JOIN` + `GROUP BY` + `COUNT`)
```sql
-- Objetivo: Calcular a quantidade de materiais cadastrados e a soma da carga horária
-- (em minutos) para cada trilha de aprendizagem, incluindo trilhas sem materiais.
SELECT
    t.nome_trilha,
    t.area_tecnica,
    COUNT(m.id_material) AS quantidade_materiais,
    COALESCE(SUM(m.tempo_estimado), 0) AS carga_horaria
FROM trilhas t
LEFT JOIN materiais m ON t.id_trilha = m.id_trilha
GROUP BY t.id_trilha, t.nome_trilha, t.area_tecnica;
```
* **Resultado Esperado:** Tabela consolidada por trilha exibindo o total de conteúdos e minutos acumulados.

---

## 7. Registro dos Casos de Teste e Matriz de Rastreabilidade

### 7.1. Casos de Teste Executados
| ID | Operação Testada | Entrada Fornecida | Resultado Esperado | Resultado Observado |
| :--- | :--- | :--- | :--- | :--- |
| **CT01** | Cadastro válido de material | Título: `"Falsos Cognatos"`, Tipo: `"Glossário"`, Tempo: `"15"`, Nível: `"Básico"`, Trilha: `"Inglês Instrumental para TI"` | Gravar no banco SQLite e listar com o nome da trilha. | Registro salvo com sucesso, exibido na listagem com o nome da trilha e somado no painel de resumo. |
| **CT02** | Campo apenas com espaços | Título: `"     "`, Tipo: `"Texto Técnico"`, Tempo: `"20"`, Trilha: `"Inglês Instrumental para TI"` | Bloquear gravação e exibir alerta de campo obrigatório. | Gravação bloqueada; exibido alerta vermelho informando que todos os campos são obrigatórios. |
| **CT03** | Erro de conversão numérica | Título: `"Verbos Modais"`, Tempo: `"quinze"`, Trilha: `"Inglês Instrumental para TI"` | Tratar `ValueError` sem quebrar a aplicação e exibir mensagem amigável. | Exibido alerta vermelho: *"Erro de formato: O tempo estimado deve ser um número inteiro (ex: 15)."* |
| **CT04** | Regra de negócio (`tempo <= 0`) | Título: `"Leitura Técnica"`, Tempo: `"-5"` ou `"0"`, Trilha: `"Inglês Instrumental para TI"` | Impedir cadastro e alertar sobre a RN03. | Exibido alerta vermelho: *"Regra de Negócio (RN03): O tempo estimado deve ser maior que zero."* |
| **CT05** | Busca e filtro (com/sem retorno) | 1ª busca: `"Cognatos"` / 2ª busca: `"Inexistente999"` | 1ª retorna o item; 2ª informa ausência de registros. | 1ª filtrou o material correspondente; 2ª exibiu mensagem *"Nenhum material encontrado."* |
| **CT06** | Edição e exclusão de material | Alterar tempo de `"15"` para `"25"`; em seguida excluir o material. | Atualizar dados/resumo e depois remover o item recalculando totais. | Tempo atualizado e refletido no resumo; após exclusão, registro removido e totais recalculados. |
| **CT07** | Cadastro duplicado de trilha | Nome da trilha: `"Inglês Instrumental para TI"` (já cadastrada) | Bloquear duplicidade conforme RN02. | Cadastro impedido; exibido alerta: *"Regra de Negócio (RN02): Já existe uma trilha com esse nome."* |

### 7.2. Matriz de Rastreabilidade
| Requisito | Descrição | Evidência no Repositório | Status |
| :--- | :--- | :--- | :--- |
| **R1** | Modelagem 1:N, PK/FK, persistência e população reproduzível | `models.py` (`Trilha`, `Material`), `seed.py` | Atendido |
| **R2** | CRUD da entidade principal, cadastro auxiliar, filtro e resumo | `routes/trilhas_routes.py`, `routes/materiais_routes.py`, `templates/` | Atendido |
| **R3** | Funções separadas, validação de espaços, formato e regras de negócio | `services/validacoes.py` (`validar_dados_trilha`, `validar_dados_material`) | Atendido |
| **R4** | Organização modular, estética e uso adequado de GET/POST | `app.py`, `models.py`, `services/`, `routes/`, `static/css/style.css`, `templates/` | Atendido |
| **R5** | Execução reproduzível e dados fictícios de demonstração | `README.md`, `requirements.txt`, `seed.py` | Atendido |

---

## 8. Limitações do Recorte

Por se tratar de um recorte funcional voltado à avaliação de PSI e Banco de Dados, o sistema não contempla autenticação de usuários, teste de nivelamento adaptativo ou gamificação (previstos para etapas futuras do Projeto Integrador), concentrando-se na gestão relacional de trilhas e materiais didáticos.

---

## 9. Declaração de Uso de Inteligência Artificial

Em conformidade com as orientações docentes, declara-se que ferramentas de Inteligência Artificial foram empregadas apenas como suporte auxiliar em:
* **Estilização (CSS):** Apoio na estruturação visual e responsividade do arquivo `static/css/style.css`.
* **Revisão Ortográfica:** Revisão gramatical e ortográfica dos textos deste Dossiê Técnico.
* **Indentação de Código:** Correção de erros de indentação e padronização visual nos arquivos Python e HTML.