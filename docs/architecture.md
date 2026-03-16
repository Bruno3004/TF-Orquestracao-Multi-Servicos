# Arquitetura do Sistema

## Componentes

### 1. Nginx Proxy (nginx-proxy)

- **Imagem:** nginx:alpine
- **Porta:** 80 (exposta)
- **Função:**
  - Load balancer
  - Proxy reverso
  - Roteamento de requisições
- **Rotas:**
  - `/` → Frontend (porta 8080)
  - `/api/*` → Backend (porta 5000)
- **Volumes:**
  - `nginx.conf` (configuração)
  - `nginx-logs` (logs persistentes)

### 2. Frontend (frontend)

- **Base:** nginx:alpine
- **Porta:** 3000 (interna)
- **Tecnologias:**
  - HTML5
  - CSS3
  - JavaScript (Vanilla)
- **Páginas:**
  - `index.html` - Lista de posts
  - `post.html` - Visualização de post
  - `novo-post.html` - Criação de post
- **Comunicação:** Consome API REST do backend

### 3. Backend (backend)

- **Base:** python:3.11-slim
- **Porta:** 5000 (interna)
- **Framework:** Flask
- **Funcionalidades:**
  - API REST completa
  - CRUD de posts
  - Conexão com banco de dados
  - Health check endpoint
- **Dependências:**
  - Flask 3.0.0
  - Flask-CORS 4.0.0
  - mysql-connector-python 8.2.0

### 4. Database (database)

- **Imagem:** mysql:8.0
- **Porta:** 3306 (interna)
- **Banco:** blogdb
- **Usuário:** bloguser
- **Volume:** blog-data (persistente)
- **Inicialização:** Script SQL automático

## Rede

### blog-network

- **Driver:** bridge
- **Isolamento:** Todos os containers na mesma rede privada
- **DNS:** Resolução automática por nome de serviço
- **Comunicação:**
  - Frontend → Backend (via nome `backend`)
  - Backend → Database (via nome `database`)
  - Nginx → Frontend/Backend (via nomes de serviço)

## Volumes

### blog-data

- **Tipo:** Named volume
- **Montagem:** `/var/lib/mysql`
- **Função:** Persistência dos dados do MySQL
- **Persistência:** Sobrevive a `docker-compose down`

### nginx-logs

- **Tipo:** Named volume
- **Montagem:** `/var/log/nginx`
- **Função:** Armazenamento de logs do Nginx
- **Persistência:** Sobrevive a restart dos containers

## Fluxo de Dados

### Criação de Post

1. Usuário preenche formulário no frontend
2. JavaScript envia POST para `/api/posts`
3. Nginx roteia para backend:5000
4. Flask valida dados e insere no MySQL
5. MySQL persiste no volume `blog-data`
6. Backend retorna sucesso
7. Frontend redireciona para lista de posts

### Listagem de Posts

1. Usuário acessa página inicial
2. JavaScript faz GET para `/api/posts`
3. Nginx roteia para backend:5000
4. Flask consulta MySQL
5. MySQL retorna dados do volume
6. Backend serializa para JSON
7. Frontend renderiza cards de posts

## Dependências entre Serviços

```
database (healthcheck)
    ↓
backend (healthcheck)
    ↓
frontend
    ↓
nginx-proxy
```

- **Database:** Inicia primeiro, aguarda healthcheck
- **Backend:** Aguarda database estar saudável
- **Frontend:** Aguarda backend estar disponível
- **Nginx:** Aguarda frontend e backend estarem prontos

## Health Checks

### Backend

- **Endpoint:** `http://localhost:5000/health`
- **Intervalo:** 30s
- **Timeout:** 10s
- **Retries:** 3

### Frontend

- **Comando:** `wget --spider http://localhost:8080`
- **Intervalo:** 30s
- **Timeout:** 10s
- **Retries:** 3

### Database

- **Comando:** `mysqladmin ping -h localhost`
- **Intervalo:** 10s
- **Timeout:** 5s
- **Retries:** 5

## Segurança

- Portas internas não expostas (8080, 5000, 3306)
- Apenas porta 80 do Nginx exposta
- Rede isolada para comunicação inter-container
- Credenciais via variáveis de ambiente
- Volumes com permissões restritas

## Escalabilidade

O sistema pode ser escalado:

- **Frontend:** Múltiplas instâncias com load balancing
- **Backend:** Múltiplas instâncias com Nginx upstream
- **Database:** Replicação master-slave (requer configuração adicional)

## Monitoramento

- Logs centralizados no volume `nginx-logs`
- Health checks automáticos
- Restart automático em caso de falha
- Status via `docker-compose ps`
