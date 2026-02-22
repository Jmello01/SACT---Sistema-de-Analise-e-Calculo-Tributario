# SACT - Sistema de Análise e Cálculo Tributário 

O SACT é uma solução de backend desenvolvida para automatizar a gestão fiscal e análise de risco financeiro para empresas prestadoras de serviço. O sistema integra processamento de dados em tempo real, cálculos tributários dinâmicos e um motor de decisão para concessão de crédito para **mercado financeiro e tributário**.

##  Tecnologias
- **Python 3.10+**: Lógica e processamento.
- **FastAPI**: Criação de rotas RESTful.
- **SQLite**: Banco de dados relacional com normalização.

##  Funcionalidades
1. **Cadastro de Empresas**: Persistência de dados com validação.
2. **Cálculo de Impostos**: Automação do cálculo de ISS (5%).
3. **Análise de Crédito**: Motor de decisão baseado em faturamento.

##  Como rodar
1. Instale as dependências: `pip install -r requirements.txt`
2. Inicie o servidor: `uvicorn app.main:app --reload`
3. Acesse a documentação automática em: `http://127.0.0.1:8000/docs`