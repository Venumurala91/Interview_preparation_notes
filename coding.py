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

n = 10

a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b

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
