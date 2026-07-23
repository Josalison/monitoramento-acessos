# 🛡️ System Access Security & Automation Pipeline

Este projeto é uma solução completa de **Automação, Processamento de Dados e Monitoramento de Segurança**. O sistema simula a coleta de logs de catracas/acessos, processa e valida regras de risco em Python, armazena os registros em um banco de dados relacional e disponibiliza um painel interativo para análise de incidentes.

---

## 🚀 Arquitetura da Solução

O pipeline de dados é dividido em 3 etapas principais:

1. **Entrada de Dados (`01_entrada.py`):** Leitura e validação de registros brutos em formato CSV contendo informações de acesso (crachá, setor, data/hora, status).
2. **Processamento & Regras de Risco (`02_processamento.py`):**
   * Avaliação automatizada de horários suspeitos (ex: acessos de madrugada entre 22h e 06h).
   * Identificação de falhas de acesso e tentativas não autorizadas.
   * Classificação do **Nível de Alerta** (`NORMAL`, `SUSPEITO`, `CRITICO`).
   * Persistência dos dados tratados no banco de dados **SQLite** (`seguranca.db`).
3. **Visualização & Dashboard (`03_dashboard.py`):**
   * Interface gráfica desenvolvida com **Streamlit** para acompanhamento em tempo real.
   * Filtros dinâmicos por setor e nível de risco.
   * Métricas de acessos críticos e distribuição por departamento.

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3.x
* **Banco de Dados:** SQLite3
* **Análise de Dados:** Pandas
* **Visualização Web:** Streamlit
* **Controle de Versão:** Git & GitHub

---

## 📂 Estrutura do Projeto

```text
project_automation/
│
├── src/
│   ├── gerador.py         # Módulo gerador de dados de teste
│   └── processador.py     # Lógica de negócio e regras de risco de segurança
│
├── 01_entrada.py          # Script de carregamento inicial dos logs
├── 02_processamento.py    # Script de execução do ETL e gravação no SQLite
├── 03_dashboard.py        # Aplicação interativa Streamlit
│
├── registros.csv          # Arquivo de dados brutos
├── seguranca.db           # Banco de dados SQLite gerado
└── README.md              # Documentação do projeto

