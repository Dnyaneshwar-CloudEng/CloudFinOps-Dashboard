
import mysql.connector

try:
    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="Yogatma@02"
    )

    if connection.is_connected():
        print("SUCCESS: MySQL Connection Established!")

except mysql.connector.Error as error:
    print("Connection Failed:", error)

finally:
    if 'connection' in locals() and connection.is_connected():
        connection.close()
