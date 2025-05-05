import sqlite3
from datetime import datetime
from app.db import get_db_connection  # assumes this exists and returns a conn with Row factory

class AdoptionService:
    """Adoption service class"""

    @staticmethod
    def get_all_applications():
        conn = get_db_connection()
        cursor = conn.execute('SELECT * FROM applications')
        applications = cursor.fetchall()
        conn.close()

        return [{
            'id': app['id'],
            'user_id': app['user_id'],
            'pet_id': app['pet_id'],
            'applicant_name': app['applicant_name'],
            'applicant_email': app['applicant_email'],
            'application_date': app['application_date'],
            'status': app['status']
        } for app in applications]

    @staticmethod
    def submit_application(data):
        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            cursor.execute('''
                INSERT INTO applications 
                (user_id, pet_id, applicant_name, applicant_email, 
                applicant_phone, applicant_address, status, application_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                data['user_id'],
                data['pet_id'],
                data['applicant_name'],
                data['applicant_email'],
                data.get('applicant_phone', ''),
                data.get('applicant_address', ''),
                'pending',
                datetime.now()
            ))

            app_id = cursor.lastrowid
            conn.commit()

            return {
                'id': app_id,
                'user_id': data['user_id'],
                'pet_id': data['pet_id'],
                'applicant_name': data['applicant_name'],
                'applicant_email': data['applicant_email'],
                'status': 'pending'
            }
        except sqlite3.Error as e:
            conn.rollback()
            raise RuntimeError(f'Database error: {e}') from e
        finally:
            conn.close()

    @staticmethod
    def get_application_status_by_user(user_id):
        conn = get_db_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("""
            SELECT status FROM applications
            WHERE user_id = ?
            ORDER BY application_date DESC
            LIMIT 1
        """, (user_id,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return row["status"]
        return None
