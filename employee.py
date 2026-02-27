import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="employee_db",
    port=3307
)
print("Connected Sucessfully")
