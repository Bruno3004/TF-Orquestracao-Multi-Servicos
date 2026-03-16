const API_URL = '/api';

// Página index.html - Listar posts
if (document.getElementById('posts-container')) {
    loadPosts();
}

// Página post.html - Visualizar post individual
if (document.getElementById('post-detail')) {
    const urlParams = new URLSearchParams(window.location.search);
    const postId = urlParams.get('id');
    if (postId) {
        loadPost(postId);
    }
}

// Página novo-post.html - Criar novo post
if (document.getElementById('post-form')) {
    document.getElementById('post-form').addEventListener('submit', createPost);
}

async function loadPosts() {
    try {
        const response = await fetch(`${API_URL}/posts`);
        const posts = await response.json();
        
        const container = document.getElementById('posts-container');
        
        if (posts.length === 0) {
            container.innerHTML = '<p class="loading">Nenhum post encontrado. Crie o primeiro!</p>';
            return;
        }
        
        container.innerHTML = posts.map(post => `
            <div class="post-card">
                <h2>${escapeHtml(post.title)}</h2>
                <div class="post-meta">
                    Por ${escapeHtml(post.author)} • ${formatDate(post.created_at)}
                </div>
                <div class="post-excerpt">
                    ${escapeHtml(post.content.substring(0, 150))}${post.content.length > 150 ? '...' : ''}
                </div>
                <div class="post-actions">
                    <a href="post.html?id=${post.id}" class="btn btn-primary">Ler mais</a>
                    <button onclick="deletePost(${post.id})" class="btn btn-danger">Deletar</button>
                </div>
            </div>
        `).join('');
    } catch (error) {
        document.getElementById('posts-container').innerHTML = 
            '<p class="error">Erro ao carregar posts</p>';
    }
}

async function loadPost(id) {
    try {
        const response = await fetch(`${API_URL}/posts/${id}`);
        const post = await response.json();
        
        document.getElementById('post-detail').innerHTML = `
            <h2>${escapeHtml(post.title)}</h2>
            <div class="post-meta">
                Por ${escapeHtml(post.author)} • ${formatDate(post.created_at)}
            </div>
            <div class="post-content">${escapeHtml(post.content)}</div>
        `;
    } catch (error) {
        document.getElementById('post-detail').innerHTML = 
            '<p class="error">Erro ao carregar post</p>';
    }
}

async function createPost(e) {
    e.preventDefault();
    
    const formData = {
        title: document.getElementById('title').value,
        author: document.getElementById('author').value,
        content: document.getElementById('content').value
    };
    
    try {
        const response = await fetch(`${API_URL}/posts`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(formData)
        });
        
        if (response.ok) {
            alert('Post criado com sucesso!');
            window.location.href = 'index.html';
        } else {
            alert('Erro ao criar post');
        }
    } catch (error) {
        alert('Erro ao criar post');
    }
}

async function deletePost(id) {
    if (!confirm('Deseja realmente deletar este post?')) return;
    
    try {
        const response = await fetch(`${API_URL}/posts/${id}`, {
            method: 'DELETE'
        });
        
        if (response.ok) {
            alert('Post deletado com sucesso!');
            loadPosts();
        } else {
            alert('Erro ao deletar post');
        }
    } catch (error) {
        alert('Erro ao deletar post');
    }
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('pt-BR');
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
