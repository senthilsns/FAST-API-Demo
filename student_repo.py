import mysql.connector
from mysql.connector import cursor


def get_connection():
    return mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Pass123**",
        database = "fdetest"
    )

def get_users():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    query = "select * from users"
    cursor.execute(query)
    users =  cursor.fetchall()
    cursor.close()
    connection.close()

    return {
        "Status" : True,
        "Message" : "User data fetched successfully",
        "data" : users
    }

def insert_user(user):
    connection  = get_connection()
    cursor = connection.cursor()

    query = "insert into users(username, email) values (%s,%s)"
    cursor.execute(query, (user.username, user.email))
    connection.commit()
    cursor.close()
    connection.close()

    return{
        "Status" : True,
        "Message" : "User data inserted successfully",
        "data" : user
    }

def update_user(user_id, user):
    connection = get_connection()
    cursor = connection.cursor()

    query = "update users set username= %s, email = %s where user_id = %s"
    cursor.execute(query,(user.username, user.email, user_id))
    connection.commit()
    cursor.close()
    connection.close()
    return{
        "Status" : True,
        "Message" : "User data updated successfully!!"
    }

def delete_user(user_id):
    connection = get_connection()
    cursor = connection.cursor()
    query = "delete from users where user_id = %s"
    cursor.execute(query, (user_id,))
    connection.commit()
    cursor.close()
    connection.close()
    return {
        "Status" : True,
        "Message" : "User data deleted successfully!!"
    }