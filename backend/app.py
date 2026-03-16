from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import time
from models.database import Database

app = Flask(__name__)
CORS(app)

db = Database(
    host=os.getenv('DB_HOST', 'database'),
    user=os.getenv('DB_USER', 'bloguser'),
    password=os.getenv('DB_PASSWORD', 'blogpass'),
    database=os.getenv('DB_NAME', 'blogdb')
)

# Aguardar banco de dados estar pronto
for _ in range(10):
    if db.connect():
        break
    time.sleep(3)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'}), 200

@app.route('/api/posts', methods=['GET'])
def get_posts():
    posts = db.get_all_posts()
    return jsonify(posts), 200

@app.route('/api/posts/<int:post_id>', methods=['GET'])
def get_post(post_id):
    post = db.get_post_by_id(post_id)
    if post:
        return jsonify(post), 200
    return jsonify({'error': 'Post não encontrado'}), 404

@app.route('/api/posts', methods=['POST'])
def create_post():
    data = request.get_json()
    
    if not data or not data.get('title') or not data.get('content') or not data.get('author'):
        return jsonify({'error': 'Dados incompletos'}), 400
    
    post_id = db.create_post(data['title'], data['content'], data['author'])
    return jsonify({'id': post_id, 'message': 'Post criado com sucesso'}), 201

@app.route('/api/posts/<int:post_id>', methods=['PUT'])
def update_post(post_id):
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'Dados incompletos'}), 400
    
    success = db.update_post(post_id, data.get('title'), data.get('content'), data.get('author'))
    
    if success:
        return jsonify({'message': 'Post atualizado com sucesso'}), 200
    return jsonify({'error': 'Post não encontrado'}), 404

@app.route('/api/posts/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    success = db.delete_post(post_id)
    
    if success:
        return jsonify({'message': 'Post deletado com sucesso'}), 200
    return jsonify({'error': 'Post não encontrado'}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
