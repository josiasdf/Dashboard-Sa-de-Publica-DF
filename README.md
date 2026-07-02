# 🏥 Dashboard de Saúde Pública do Distrito Federal

## 📌 Descrição do Projeto

Este projeto foi desenvolvido como atividade acadêmica com o objetivo de construir um Dashboard Interativo utilizando **Python**, **Streamlit** e **SQL Server** para análise dos dados de atendimentos da Saúde Pública do Distrito Federal.

O sistema realiza consultas diretamente no banco de dados SQL Server e apresenta indicadores e gráficos que auxiliam na análise dos atendimentos realizados.

---

## 👨‍💻 Tecnologias Utilizadas

- Python 3.x
- Streamlit
- Pandas
- Plotly Express
- SQL Server
- PyODBC

---

## 📂 Estrutura do Projeto

```
Projeto/
│
├── app.py
├── README.md
├── julho_agosto_setembro.csv
└── Banco de Dados SQL Server
```

---

## 📊 Funcionalidades

- Conexão com SQL Server
- Leitura dos dados diretamente do banco
- Dashboard interativo
- Indicadores (KPIs)
- Total de atendimentos
- Quantidade de procedimentos
- Quantidade de unidades de saúde
- Média de atendimentos
- Gráfico dos 10 procedimentos mais realizados
- Gráfico de distribuição dos tipos de atendimento
- Evolução dos atendimentos por mês
- Filtro por Unidade de Saúde

---

## 🗄 Banco de Dados

Banco utilizado:

```
SaudeDF
```

Tabela:

```
dbo.Atendimentos
```

---

## ▶ Como executar o projeto

### 1. Clone o repositório

```bash
git clone  https://github.com/josiasdf/Dashboard-Sa-de-Publica-DF.git
```

### 2. Entre na pasta

```bash
cd Dashboard-Sa-de-Publica-DF
```

### 3. Instale as dependências

```bash
pip install streamlit pandas plotly pyodbc
```

### 4. Execute o projeto

```bash
streamlit run app.py
```

---

## 🔧 Configuração da conexão

No arquivo **app.py**, configure a conexão conforme seu SQL Server:

```python
SERVER=DESKTOP-RMDFT6M
DATABASE=SaudeDF
Trusted_Connection=yes
```

Caso utilize autenticação SQL Server, informe usuário e senha.

---

## 📈 Dashboard

O painel apresenta:

- Total de Atendimentos
- Total de Procedimentos
- Total de Unidades de Saúde
- Média de Atendimentos
- Top 10 Procedimentos
- Distribuição dos Tipos de Atendimento
- Evolução Mensal
- Visualização dos dados

---

## 📚 Objetivo Acadêmico

Aplicar conceitos de:

- Banco de Dados
- SQL Server
- Business Intelligence
- Visualização de Dados
- Python para Ciência de Dados
- Streamlit

---

## 👥 Equipe

Equipe 04

---

## 📄 Licença

Projeto desenvolvido exclusivamente para fins acadêmicos.