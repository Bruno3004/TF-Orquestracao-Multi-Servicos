SET NAMES utf8mb4;

CREATE TABLE IF NOT EXISTS posts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    author VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

INSERT INTO posts (title, content, author) VALUES
('Bem-vindo ao Blog!', 'Este é o primeiro post do nosso sistema de blog. Aqui você pode criar, visualizar, editar e deletar posts de forma simples e eficiente.', 'Admin'),
('Docker e Containers', 'Docker é uma plataforma que permite criar, testar e implantar aplicações rapidamente usando containers. Containers são unidades padronizadas de software que empacotam código e todas as suas dependências.', 'DevOps Team'),
('Orquestração com Docker Compose', 'Docker Compose é uma ferramenta para definir e executar aplicações Docker multi-container. Com um único arquivo YAML, você pode configurar todos os serviços da sua aplicação.', 'Tech Writer');
