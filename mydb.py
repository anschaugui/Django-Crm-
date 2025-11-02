import mysql.connector 


dataBase = mysql.connector.connect(
    host = 'localhost',
    port = '3306',
    user = 'root',
    passwd = 'senha123',
    auth_plugin = 'mysql_native_password'

)

#prepare a cursor object 
cursorObject = dataBase.cursor()

#create a databbase

cursorObject.execute("CREATE DATABASE guilherme ")

print('all done') 
