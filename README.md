# TF03 - Sistema de Blog Multi-Container

## Aluno

- **Nome:** Bruno Pereira dos Santos
- **RA:** 6324550
- **Curso:** Análise e Desenvolvimento de Sistemas

## Arquitetura

- **Nginx Proxy:** Load balancer e proxy reverso
- **Frontend:** Interface web (HTML/CSS/JS)
- **Backend:** API REST (Python/Flask)
- **Database:** MySQL 8.0 com persistência

## Como Executar

### Pré-requisitos

- Docker e Docker Compose instalados

### Execução

```bash
# Clone o repositório
git clone https://github.com/Bruno3004/TF-Orquestracao-Multi-Servicos.git
cd TF03

# Subir todos os serviços
docker-compose up -d --build

# Verificar status
docker-compose ps

# Acessar aplicação
# Frontend: http://localhost:8080
# API: http://localhost:8080/api/posts
```

## Funcionalidades

✅ Listar posts existentes  
✅ Visualizar post individual  
✅ Criar novo post  
✅ Editar post existente  
✅ Deletar post

## Endpoints da API

- `GET /health` - Health check da API
- `GET /api/posts` - Lista todos os posts
- `GET /api/posts/:id` - Obtém post específico
- `POST /api/posts` - Cria novo post
- `PUT /api/posts/:id` - Atualiza post
- `DELETE /api/posts/:id` - Remove post

## Comandos Úteis

```bash
# Ver logs de todos os serviços
docker-compose logs -f

# Ver logs de serviço específico
docker-compose logs -f backend

# Parar todos os serviços
docker-compose down

# Parar e remover volumes
docker-compose down -v

# Reconstruir containers
docker-compose up -d --build

# Acessar container do backend
docker exec -it blog-backend bash

# Acessar MySQL
docker exec -it blog-database mysql -u bloguser -pblogpass blogdb
```

## Persistência

- **Dados do banco:** Volume `blog-data`
- **Logs do Nginx:** Volume `nginx-logs`
- **Dados sobrevivem a restart dos containers**

## Estrutura do Projeto

```
TF03/
├── README.md
├── docker-compose.yml
├── nginx/
│   └── nginx.conf
├── frontend/
│   ├── Dockerfile
│   ├── index.html
│   ├── post.html
│   ├── novo-post.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
├── backend/
│   ├── Dockerfile
│   ├── app.py
│   ├── requirements.txt
│   └── models/
│       ├── __init__.py
│       └── database.py
├── database/
│   ├── init.sql
│   └── schema.sql
└── docs/
    ├── api.md
    └── architecture.md
```

## Tecnologias Utilizadas

- **Docker & Docker Compose** - Orquestração de containers
- **Nginx** - Proxy reverso e load balancer
- **Python 3.11** - Linguagem do backend
- **Flask** - Framework web
- **MySQL 8.0** - Banco de dados relacional
- **HTML/CSS/JavaScript** - Frontend

## Rede e Comunicação

- **Rede:** `blog-network` (bridge)
- **Comunicação inter-container:** Via nomes de serviço
- **Isolamento:** Apenas porta 80 exposta externamente

## Health Checks

Todos os serviços possuem health checks configurados:

- **Backend:** Verifica endpoint `/health`
- **Frontend:** Verifica disponibilidade HTTP
- **Database:** Verifica conexão MySQL

## Troubleshooting

### Containers não iniciam

```bash
docker-compose logs
```

### Erro de conexão com banco

```bash
docker-compose logs database
docker-compose logs backend
```

### Frontend não carrega

```bash
docker-compose logs nginx-proxy
docker-compose logs frontend
```

### Resetar tudo

```bash
docker-compose down -v
docker-compose up -d --build
```

## Documentação Adicional

- [Documentação da API](docs/api.md)
- [Arquitetura do Sistema](docs/architecture.md)
