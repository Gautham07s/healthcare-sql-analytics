
import mysql.connector
def get_connection():
    return mysql.connector.connect(host='localhost',user='root',password='Sql@7*1=7',database='healthcare_db')
