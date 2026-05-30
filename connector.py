import mysql.connector
#datos de configuracion de la base de datos 
config = {
   'user' : 'root',
   'password' : 'tucontraseña',
   'host' : 'localhost',
   'database' : 'pet_care_db',
   'port' : 3306
       
}
connection = None
try: 
    connection = mysql.connector.connect(**config)
    if connection.is_connected():
        print("conexion exitosa")
except mysql.connector.Error as error: 
    print ("error al conectar", error)