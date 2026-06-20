# QA Framework: Python API & SQL Validator

Este projeto é o núcleo da **Fase 2 do Roadmap de Qualidade**, provando proficiência em testes automatizados integrando as camadas de Contrato (HTTP/REST) e Persistência de Dados (SQL).

O grande diferencial deste framework é unir ferramentas híbridas de QA:
1. **Zero Code / CI:** Automação de API via Postman/Newman.
2. **Code / DB:** Automação via Python (`pytest`, `requests`) integrada a validações SQL diretas (`psycopg2`) no banco PostgreSQL.

## 📁 Estrutura da Aplicação (SUT)
A aplicação local que estamos testando consiste em uma API de Ingestão de Clientes construída em **FastAPI** conectada a um banco **PostgreSQL** provisionado via Docker.

Para subir a infraestrutura:
```bash
docker-compose up --build
```
