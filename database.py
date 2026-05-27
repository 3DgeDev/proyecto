import pyodbc
from config import DB_CONFIG

class Database:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._connection = None
        return cls._instance

    def connect(self):
        if self._connection is None:
            try:
                conn_str = (
                    f"Driver={DB_CONFIG['driver']};"
                    f"Server={DB_CONFIG['server']};"
                    f"Database={DB_CONFIG['database']};"
                )
                if DB_CONFIG.get('trusted_connection') == 'yes':
                    conn_str += "Trusted_Connection=yes;"
                else:
                    conn_str += f"UID={DB_CONFIG['uid']};PWD={DB_CONFIG['pwd']};"
                self._connection = pyodbc.connect(conn_str)
            except pyodbc.Error as e:
                raise ConnectionError(f"Error conectando a SQL Server: {e}")
        return self._connection

    def get_connection(self):
        return self.connect()

    def execute_query(self, query, params=None, fetch=True):
        conn = self.connect()
        cursor = conn.cursor()
        try:
            cursor.execute(query, params or ())
            if fetch:
                columns = [desc[0] for desc in cursor.description] if cursor.description else []
                rows = cursor.fetchall()
                return [dict(zip(columns, row)) for row in rows]
            conn.commit()
            return cursor.rowcount
        except pyodbc.Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()

    def execute_procedure(self, proc_name, params=None):
        conn = self.connect()
        cursor = conn.cursor()
        try:
            if params:
                placeholders = ','.join(['?' for _ in params])
                cursor.execute(f"EXEC {proc_name} {placeholders}", params)
            else:
                cursor.execute(f"EXEC {proc_name}")
            while cursor.description is None:
                if not cursor.nextset():
                    return []
            columns = [desc[0] for desc in cursor.description]
            rows = cursor.fetchall()
            result = [dict(zip(columns, row)) for row in rows]
            while cursor.nextset():
                pass
            return result
        except pyodbc.Error as e:
            raise e
        finally:
            cursor.close()

    def close(self):
        if self._connection:
            self._connection.close()
            self._connection = None

    def test_connection(self):
        try:
            conn = self.connect()
            cursor = conn.cursor()
            cursor.execute("SELECT 1")
            return True
        except:
            return False
