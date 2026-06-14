import psycopg2

class User:
    def __init__(self, db_database = 'postgres', db_user = 'postgres', db_password = '2502', db_host = 'localhost', db_port = 5432 ):
        self.conn = psycopg2.connect(
                database = db_database,
                user = db_user,
                password = db_password,
                host = db_host,
                port = db_port
        )
        self.cursor = self.conn.cursor()

    def get_users(self):
        get_user_query = f'select * from users'
        self.cursor.execute(get_user_query)
        return self.cursor.fetchall()
    
u = User().get_users()
print(u)