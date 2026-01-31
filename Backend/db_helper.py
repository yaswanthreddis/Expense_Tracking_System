#CRUD
import mysql.connector
from contextlib import contextmanager
import logging
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Build the full path for server.log inside that folder
LOG_FILE = os.path.join(BASE_DIR, "server.log")


logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s')
    

#Connecting to Database
@contextmanager
def get_db_cursor(commit=False):
    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="expense_manager"
    )
    if connection.is_connected():
        print("Connection Sucessfull")
    else:
        print("Connection Failed")
    
    cursor=connection.cursor(dictionary=True)#You need mention dictonary=True while creating cursor object so the response will be returned in dict format
    yield cursor
    if commit:
        connection.commit()

    cursor.close()
    connection.close()

def fetch_all_records():
        logging.info(f" fetch_all_records is called")
        with get_db_cursor() as cursor:#this our contxet manager when we go out of context then both cursor and connection will be closed
            cursor.execute('select * from expenses')
            expenses=cursor.fetchall()
            for expense in expenses:
                print(expense)
    
#connection.close() #For cleaning up resources

def fetch_expense_for_date(expense_date):
    logging.info(f" fetch_expense_for_date is called with {expense_date}")
    with get_db_cursor() as cursor:
        cursor.execute('select * from expenses where expense_date=%s',(expense_date,))
        expenses=cursor.fetchall()
        return expenses if expenses else []

def fetch_expense_summary(start_date,end_date):
    logging.info(f" fetch_expense_summary is called with {start_date} and {end_date}")
    with get_db_cursor() as cursor:
        cursor.execute('''WITH total AS (
                            SELECT SUM(amount) AS total_amount
                            FROM expenses
                            WHERE expense_date BETWEEN '2024-08-01' AND '2024-08-05'
                        )
                        SELECT 
                            e.category,
                            SUM(e.amount) AS amount,
                            ROUND(SUM(e.amount) / t.total_amount * 100) AS amount_pct
                        FROM expenses e
                        JOIN total t ON 1=1
                        WHERE e.expense_date BETWEEN %s AND %s
                        GROUP BY e.category, t.total_amount; ''',(start_date,end_date))
        expense=cursor.fetchall()
        if expense:return expense 
        else:print("No Expense Found")

def fetch_expense_summary_by_month():
    logging.info(f" fetch_expense_summary_by_date is called")
    with get_db_cursor() as cursor:
        cursor.execute('select max(month(expense_date)) as Month_no,monthname(expense_date) as Month_Name,sum(amount) Total from expenses group by Month_name;')
        expenses=cursor.fetchall()
        return expenses if expenses else []
    
def delete_expense_for_date(expense_date):
    logging.info(f" delete_expense_for_date is called with {expense_date}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute('delete from expenses where expense_date=%s',(expense_date,))
                  
def insert_expense(expense_date, amount, category, notes):
    logging.info(f" insert_expense is called with {expense_date}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute('insert into expenses (expense_date, amount, category, notes) values(%s,%s,%s,%s)',(expense_date, amount, category, notes))

if __name__=='__main__':
    #insert_expense('2026-01-27',200,'Entertainment','Funky Movie')
    #delete_expense_for_date('2026-01-27')
    logging.info("Program started")   # This will force log creation
    expense=fetch_expense_for_date('2026-01-27')
    summary=fetch_expense_summary('2024-08-01','2024-08-05')
    for record in summary:
        print(record)
    