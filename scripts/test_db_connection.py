from database.db_connection import get_db_connection

connection = get_db_connection()

if connection:
    cursor = connection.cursor()

    cursor.execute("SELECT DATABASE(), VERSION()")
    result = cursor.fetchone()

    print("Database:", result[0])
    print("MySQL Version:", result[1])

    cursor.close()
    connection.close()

    print("Database connection test completed!")

else:
    print("Unable to connect to MySQL.")