import mysql.connector
from mysql.connector import Error

class Database:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                charset='utf8mb4'
            )
            print("Conexão com banco de dados estabelecida")
            return True
        except Error as e:
            print(f"Erro ao conectar ao banco: {e}")
            return False

    def _ensure_connection(self):
        try:
            self.connection.ping(reconnect=True)
        except Exception:
            self.connect()

    def get_all_posts(self):
        self._ensure_connection()
        cursor = self.connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM posts ORDER BY created_at DESC")
        posts = cursor.fetchall()
        cursor.close()
        return posts

    def get_post_by_id(self, post_id):
        self._ensure_connection()
        cursor = self.connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM posts WHERE id = %s", (post_id,))
        post = cursor.fetchone()
        cursor.close()
        return post

    def create_post(self, title, content, author):
        self._ensure_connection()
        cursor = self.connection.cursor()
        query = "INSERT INTO posts (title, content, author) VALUES (%s, %s, %s)"
        cursor.execute(query, (title, content, author))
        self.connection.commit()
        post_id = cursor.lastrowid
        cursor.close()
        return post_id

    def update_post(self, post_id, title=None, content=None, author=None):
        self._ensure_connection()
        cursor = self.connection.cursor()
        
        updates = []
        values = []
        
        if title:
            updates.append("title = %s")
            values.append(title)
        if content:
            updates.append("content = %s")
            values.append(content)
        if author:
            updates.append("author = %s")
            values.append(author)
        
        if not updates:
            return False
        
        values.append(post_id)
        query = f"UPDATE posts SET {', '.join(updates)} WHERE id = %s"
        cursor.execute(query, values)
        self.connection.commit()
        affected = cursor.rowcount
        cursor.close()
        return affected > 0

    def delete_post(self, post_id):
        self._ensure_connection()
        cursor = self.connection.cursor()
        cursor.execute("DELETE FROM posts WHERE id = %s", (post_id,))
        self.connection.commit()
        affected = cursor.rowcount
        cursor.close()
        return affected > 0
