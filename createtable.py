import mysql.connector as mydbconnection
from mysql.connector import Error

# ====== Creating a Table =======

# try:
# 	conn = mydbconnection.connect(database='usersdb', user='root',password='root', port ='3306')
# 	cursor=conn.cursor()
# 	myquery2 = "CREATE TABLE `laptop` (`Id` int(11) NOT NULL,\
#   `Name` varchar(250) NOT NULL,\
#   `Price` float NOT NULL,\
#   `Purchase_date` date NOT NULL)"
# 	cursor.execute(myquery2)
# 	print("Table is created")
# except Error as e:
#     print("Failed tocreate table {}".format(e))
# finally:
#    if conn.is_connected():
#     conn.close()
#     print("MySQL connection is closed")


# ====== Example 1: Insert a Single Row into MySQL Table from Python =======

# try:
#     conn = mydbconnection.connect(database='usersdb', user='root',password='root', port='3306')

#     mySql_insert_query = """INSERT INTO Laptop (Id, Name, Price, Purchase_date) 
#                            VALUES 
#                            (15, 'Lenovo ThinkPad P71', 6459, '2019-08-14') """

#     cursor = conn.cursor()
#     cursor.execute(mySql_insert_query)
#     conn.commit()
#     print(cursor.rowcount, "Record inserted successfully into Laptop table")
#     cursor.close()

# except Error as e:
#     print("Failed to insert record into Laptop table {}".format(error))

# finally:
#    if conn.is_connected():
#     conn.close()
#     print("MySQL connection is closed")


# ======= Example 2: Use Python Variables in a MySQL Insert Query ========

# def insert_varibles_into_table(id, name, price, purchase_date):
#     try:
#         conn = mydbconnection.connect(database='usersdb', user='root',password='root', port ='3306')
#         cursor = conn.cursor()
#         mySql_insert_query = """INSERT INTO Laptop (Id, Name, Price, Purchase_date)VALUES (%s, %s, %s, %s) """                  

#         record = (id, name, price, purchase_date)
#         cursor.execute(mySql_insert_query, record)
#         conn.commit()
#         print("Record inserted successfully into Laptop table")

#     except Error as error:
#         print("Failed to insert into MySQL table {}".format(error))

#     finally:
#         if conn.is_connected():
#             cursor.close()
#             conn.close()
#             print("MySQL connection is closed")


# insert_varibles_into_table(2, 'Area 51M', 6999, '2019-04-14')
# insert_varibles_into_table(3, 'MacBook Pro', 2499, '2019-06-20')


#  ======= Example 3: Insert multiple rows into MySQL Table using cursor’s executemany() =======

import mysql.connector as mydbconnection
from mysql.connector import Error

try:
    conn = mydbconnection.connect(database='usersdb', user='root',password='root', port ='3306')

    mySql_insert_query = """INSERT INTO Laptop (Id, Name, Price, Purchase_date) 
                           VALUES (%s, %s, %s, %s) """

    records_to_insert = [(4, 'HP Pavilion Power', 1999, '2019-01-11'),
                         (5, 'MSI WS75 9TL-496', 5799, '2019-02-27'),
                         (6, 'Microsoft Surface', 2330, '2019-07-23')]
    cursor = conn.cursor()
    cursor.executemany(mySql_insert_query, records_to_insert)
    conn.commit()
    print(cursor.rowcount, "Record inserted successfully into Laptop table")

except Error as error:
    print("Failed to insert record into MySQL table {}".format(error))

finally:
    if conn.is_connected():
        cursor.close()
        conn.close()
        print("MySQL connection is closed")

