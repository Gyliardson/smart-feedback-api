# Smart Feedback API

> Microsserviço de Classificação Inteligente de Chamados via GenAI Local (Ollama)

[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Container-2496ED?logo=docker)](https://www.docker.com/)
[![Ollama](https://img.shields.io/badge/AI-Ollama-black)](https://ollama.com/)

## Sobre o Projeto

O **Smart Feedback API** é uma solução de Engenharia de IA projetada para automatizar a triagem de suporte técnico. Diferente de sistemas tradicionais baseados em palavras-chave (RegEx), este projeto utiliza **Large Language Models (LLMs)** rodando localmente para "ler" e interpretar o contexto da reclamação do usuário.

A API recebe um texto não estruturado e retorna um JSON estruturado contendo:
* **Sentimento:** (Positivo, Negativo, Neutro)
* **Categoria:** (Hardware, Software, Rede, Acesso, Outros)
* **Prioridade:** (Alta, Média, Baixa)

O objetivo é reduzir o tempo humano de triagem (L1 Support) e agilizar o roteamento de tickets críticos.

---

## Arquitetura e Tech Stack

O projeto segue os princípios de **Clean Architecture** e **12-Factor App**.

* **Linguagem:** Python 3.12
* **Web Framework:** FastAPI (Async I/O)
* **Validação de Dados:** Pydantic (Strong Typing)
* **GenAI Engine:** Ollama (Llama 3 via API local)
* **Deploy:** Docker (Multi-stage build otimizado)

### Fluxo de Dados

```mermaid
graph LR
    User["Usuário/Frontend"] -->|POST /analyze| API["FastAPI Container"]
    API -->|Validation| Pydantic["Schema Check"]
    Pydantic -->|Valid JSON| Service["LLM Service"]
    Service -->|Async HTTP Request| Ollama["Ollama Host (Llama 3)"]
    Ollama -->|Structured JSON| Service
    Service -->|Response| User
```

---

## Como Rodar

### Pré-requisitos
1.  **Docker** instalado.
2.  **Ollama** instalado e rodando na máquina host.
3.  Modelo Llama 3 baixado (`ollama pull llama3.1.3:latest` ou similar).

### 1. Configuração do Ollama
Certifique-se de que o Ollama está servindo na porta padrão:
```bash
ollama serve
```

### 2. Rodando com Docker (Recomendado)

O container foi otimizado para produção (imagem `slim`, usuário não-root).

```bash
# 1. Construir a imagem
docker build -t smart-feedback-api .

# 2. Rodar o container
# Nota: Usei host.docker.internal para o container acessar o Ollama no host

# Windows / Mac:
docker run -p 8000:8000 -e OLLAMA_URL="http://host.docker.internal:11434/api/chat" smart-feedback-api

# Linux:
docker run --network="host" smart-feedback-api
```

### 3. Testando a API
Acesse a documentação automática (Swagger UI) no navegador:
* **URL:** `http://localhost:8000/docs`

---

## Estrutura do Projeto

```text
smart-feedback-api/
├── app/
│   ├── main.py            # Entrypoint e Rotas
│   ├── models/            # Schemas Pydantic e Enums
│   └── services/          # Lógica de Negócio e Integração com LLM
├── Dockerfile             # Build Otimizado (Python 3.12-slim)
├── requirements.txt       # Dependências congeladas
└── README.md              # Documentação
```

---

## Exemplos de Teste

**Payload (JSON de Entrada):**
```json
{
  "ticket_id": "TICKET-2024",
  "text": "O servidor caiu novamente e estamos perdendo vendas! Preciso de ajuda urgente."
}
```

**Response (Saída da IA):**
```json
{
  "ticket_id": "TICKET-2024",
  "sentiment": "negative",
  "category": "hardware",
  "priority": "high",
  "confidence_score": 0.95
}
```

---

## Autor

Desenvolvido como parte do portfólio de transição de carreira para Engenharia de IA.
Focado em: **Clean Code**, **Microsserviços** e **LLMs Locais**.
