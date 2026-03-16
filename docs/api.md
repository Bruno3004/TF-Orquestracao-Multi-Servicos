# Documentação da API

## Base URL

```
http://localhost:8080/api
```

## Endpoints

### Health Check

Verifica se a API está funcionando.

**Endpoint:** `GET /health`

**Resposta:**

```json
{
  "status": "healthy"
}
```

---

### Listar Todos os Posts

Retorna todos os posts do blog ordenados por data de criação (mais recentes primeiro).

**Endpoint:** `GET /api/posts`

**Resposta:**

```json
[
  {
    "id": 1,
    "title": "Título do Post",
    "content": "Conteúdo completo do post...",
    "author": "Nome do Autor",
    "created_at": "2024-01-15 10:30:00",
    "updated_at": "2024-01-15 10:30:00"
  }
]
```

---

### Obter Post Específico

Retorna um post específico pelo ID.

**Endpoint:** `GET /api/posts/:id`

**Parâmetros:**

- `id` (path) - ID do post

**Resposta de Sucesso:**

```json
{
  "id": 1,
  "title": "Título do Post",
  "content": "Conteúdo completo do post...",
  "author": "Nome do Autor",
  "created_at": "2024-01-15 10:30:00",
  "updated_at": "2024-01-15 10:30:00"
}
```

**Resposta de Erro (404):**

```json
{
  "error": "Post não encontrado"
}
```

---

### Criar Novo Post

Cria um novo post no blog.

**Endpoint:** `POST /api/posts`

**Headers:**

```
Content-Type: application/json
```

**Body:**

```json
{
  "title": "Título do Post",
  "content": "Conteúdo completo do post...",
  "author": "Nome do Autor"
}
```

**Resposta de Sucesso (201):**

```json
{
  "id": 4,
  "message": "Post criado com sucesso"
}
```

**Resposta de Erro (400):**

```json
{
  "error": "Dados incompletos"
}
```

---

### Atualizar Post

Atualiza um post existente.

**Endpoint:** `PUT /api/posts/:id`

**Parâmetros:**

- `id` (path) - ID do post

**Headers:**

```
Content-Type: application/json
```

**Body (todos os campos são opcionais):**

```json
{
  "title": "Novo Título",
  "content": "Novo Conteúdo",
  "author": "Novo Autor"
}
```

**Resposta de Sucesso:**

```json
{
  "message": "Post atualizado com sucesso"
}
```

**Resposta de Erro (404):**

```json
{
  "error": "Post não encontrado"
}
```

---

### Deletar Post

Remove um post do blog.

**Endpoint:** `DELETE /api/posts/:id`

**Parâmetros:**

- `id` (path) - ID do post

**Resposta de Sucesso:**

```json
{
  "message": "Post deletado com sucesso"
}
```

**Resposta de Erro (404):**

```json
{
  "error": "Post não encontrado"
}
```

---

## Códigos de Status HTTP

- `200 OK` - Requisição bem-sucedida
- `201 Created` - Recurso criado com sucesso
- `400 Bad Request` - Dados inválidos ou incompletos
- `404 Not Found` - Recurso não encontrado
- `500 Internal Server Error` - Erro no servidor

## Exemplos de Uso

### cURL

**Listar posts:**

```bash
curl http://localhost/api/posts
```

**Criar post:**

```bash
curl -X POST http://localhost/api/posts \
  -H "Content-Type: application/json" \
  -d '{"title":"Meu Post","content":"Conteúdo aqui","author":"João"}'
```

**Deletar post:**

```bash
curl -X DELETE http://localhost/api/posts/1
```
