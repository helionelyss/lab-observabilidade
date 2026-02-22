# 🚀 Multilayer Observability Lab (SRE/DevOps)

Este projeto simula uma aplicação multicontainer moderna, desenvolvida para demonstrar conceitos avançados de **Observabilidade**, **SRE** e **Infraestrutura como Código (IaC)**. O laboratório foi construído em ambiente **Fedora Linux** e utiliza o stack da Grafana Labs para monitoramento.

## 🏗️ Arquitetura do Sistema

A stack é composta pelos seguintes serviços, todos orquestrados via Docker Compose:

* **Frontend**: Interface em Python (Streamlit) para interação e disparo de stress tests.
* **Backend**: API FastAPI instrumentada para expor métricas nativas do Prometheus (`/metrics`).
* **Database**: PostgreSQL para persistência de dados do sistema, com inicialização automática (`init.sql`).
* **Monitoring**: 
    * **Prometheus**: Coleta e armazenamento de métricas de séries temporais.
    * **Loki**: Agregação e consulta de logs centralizados.
    * **Promtail**: Agente de coleta de logs dos containers Docker no host Fedora.
    * **Grafana**: Visualização de dashboards com provisionamento automático de Data Sources.



## 🛠️ Tecnologias Utilizadas

* **Linguagem**: Python 3.11+ (FastAPI & Streamlit)
* **Containers**: Docker & Docker Compose
* **Observabilidade**: Prometheus, Loki, Promtail e Grafana
* **Banco de Dados**: PostgreSQL 15
* **Sistema Host**: Fedora 43 (Workstation/WSL)

## 🚀 Como Executar o Laboratório

### 1. Pré-requisitos
Certifique-se de que o Docker e o plugin Compose estão instalados no seu Fedora:
```bash
sudo dnf install docker-ce docker-compose-plugin


2. Deploy do Stack

Na raiz do projeto, execute o comando para construir e subir os serviços:
Bash

docker compose up -d --build

3. Acessos Rápidos
Serviço	URL	Credenciais
Frontend	http://localhost:8501	-
Backend API	http://localhost:8000/docs	-
Prometheus	http://localhost:9090	-
Grafana	http://localhost:3000	admin / admin
📊 Cenários de Observabilidade
Simulação de Carga (CPU Stress)

O backend possui um endpoint /stress que executa cálculos intensivos para gerar carga real de CPU, permitindo validar alertas e dashboards no Grafana.
Centralização de Logs

Graças ao provisionamento automático, ao abrir o Grafana e acessar o Explore, você poderá filtrar logs usando a label {container="app_backend"} para visualizar o tráfego em tempo real.
🔒 Persistência e IaC

    Persistência: O Grafana utiliza volumes Docker para garantir que dashboards não sejam perdidos ao reiniciar o stack.

    Provisionamento: Data Sources (Prometheus e Loki) são configurados via código em monitoring/datasources/datasource.yml