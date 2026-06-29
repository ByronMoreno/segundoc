import psycopg2

class Database:
    def __init__(self):
        self.conn = psycopg2.connect(
            host="localhost",
            database = "segundoc",
            user = "postgres",
            password="",
            port=5432
        )
    
    def execute (self, sql, params=None):
        """
        Comentarios de varias lineas
        SELECT, INSERT, UPDATE, DELETE
        """
        #Definir el cursor
        cursor = self.conn.cursor()
        #Ejecutar el cursor
        cursor.execute(sql, params or ())
        #Condicion para ejecutar el select
        if sql.strip().lower().startswith("select"):
            result = cursor.fetchall()
        else:
            self.conn.commit()
            result = None
        #Cerrar el cursor
        cursor.close()
        #Retorno el dato correspondiente
        return result
    #Metodo para cerrar la conexion a la base de datos
    def close(self):
        self.conn.close()
        
