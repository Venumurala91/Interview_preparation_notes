Recursion Example: Flattening a Nested List 

a=[1,2,3,[4,5,[6,7,[8,9],10]]]


def flatten_list(a):
    c=[]
    for i in a:
        if type(i) is list:
            c.extend(flatten_list(i))
        else:
            c.append(i)
            
    
    return c
            

print(flatten_list(a))



# output= a=[1,2,3,[4,5,[6,7,[8,9],10]]]
======================================================================
A closure is a function that remembers variables from its outer function, even after the outer function has finished executing.

👉 Function + remembered data = closure


def outer(x):
    def inner(y):
        return x + y
    return inner

add_five = outer(5)
print(add_five(3))  # 8
======================================================================
CREATE DATABASE company_db;

USE company_db;




CREATE TABLE employees (
    emp_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    department VARCHAR(50),
    salary DECIMAL(10,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


INSERT INTO employees (name, email, department, salary)
VALUES ('John Doe', 'john@example.com', 'IT', 60000);



import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="company_db"
)

cursor = conn.cursor()

query = """
INSERT INTO employees (name, email, department, salary)
VALUES (%s, %s, %s, %s)
"""

data = ("David", "david@example.com", "IT", 70000)

cursor.execute(query, data)
conn.commit()

cursor.close()
conn.close()



def login_required(func):
    def wrapper():
        user_logged_in = True
        if user_logged_in:
            func()
        else:
            print("Please login first")
    return wrapper


@login_required
def view_dashboard():
    print("Welcome to dashboard")


view_dashboard()