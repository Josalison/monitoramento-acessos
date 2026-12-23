# 🛡️ Monitoramento de Acessos com Python, SQLite e Streamlit

Projeto de estudo que classifica registros de acesso (crachá, setor, horário e status) por nível de risco e mostra o resultado em um painel. **Os dados são simulados.**

## ⚙️ Como funciona

| Etapa | Arquivo | O que faz |
|---|---|---|
| Entrada | `01_entrada.py` | Gera o CSV com registros de acesso simulados |
| Processamento | `02_processamento.py` | Aplica as regras de risco e grava em SQLite |
| Painel | `03_dashboard.py` | Mostra métricas, gráficos e filtro por nível de risco |

## 🚦 Regras de risco

| Nível | Quando |
|---|---|
| `CRITICO` | Acesso negado |
| `SUSPEITO` | Acesso permitido entre 22h e 6h |
| `NORMAL` | Demais acessos |

## 🛠️ Tecnologias

Python, SQLite, Pandas, Streamlit e Pytest.

## 🚀 Como executar

Depois de baixar o repositório, na pasta do projeto:

```bash
pip install -r requirements.txt
python 01_entrada.py
python 02_processamento.py
streamlit run 03_dashboard.py
```

Para rodar os testes:

```bash
pytest
```
