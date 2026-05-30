import connector

if connector.connection.is_connected():
    print("\n--- probando consulta ---")
    
    cursor = connector.connection.cursor()
    
    cursor.execute("SELECT DATABASE();")
    resultado = cursor.fetchone()
    print(f"Base de datos conectada: {resultado}")
    
    cursor.execute("SHOW TABLES;")
    print("\ntablas en la base de datos:")
    for table in cursor.fetchall():
        print(f"  - {table}")
    
    cursor.close()
    
    print("funciona correctamente!")