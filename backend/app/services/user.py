import sqlite3
from app.db import get_db_connection

class UserService:
    """UserService class"""

    @staticmethod
    def get_user_profile(user_id):
        conn = get_db_connection()
        conn.row_factory = sqlite3.Row
        try:
            user = conn.execute(
                'SELECT * FROM users WHERE id = ?',
                (user_id,)
            ).fetchone()
            if not user:
                return None

            return {
                "id": user["id"],
                "username": user["username"],
                "email": user["email"],
                "first_name": user["first_name"],
                "last_name": user["last_name"],
                "phone": user["phone"],
                "address": user["address"]
            }
        finally:
            conn.close()

    @staticmethod
    def update_user_profile(user_id, data):
        conn = get_db_connection()
        try:
            cur = conn.cursor()
            cur.execute('''
                UPDATE users
                SET username = ?, email = ?, first_name = ?, last_name = ?, phone = ?, address = ?
                WHERE id = ?
            ''', (
                data.get("username"),
                data.get("email"),
                data.get("first_name"),
                data.get("last_name"),
                data.get("phone"),
                data.get("address"),
                user_id
            ))
            conn.commit()
            return cur.rowcount > 0
        except sqlite3.Error:
            conn.rollback()
            raise
        finally:
            conn.close()

    @staticmethod
    def delete_user_account(user_id):
        conn = get_db_connection()
        try:
            cur = conn.cursor()
            cur.execute('DELETE FROM users WHERE id = ?', (user_id,))
            conn.commit()
            return cur.rowcount > 0
        except sqlite3.Error:
            conn.rollback()
            raise
        finally:
            conn.close()
