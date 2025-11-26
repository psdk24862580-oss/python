Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> a = int(input())
... b = int(input())
... op = input("Enter + - * / : ")
... 
... if op == '+':
...     print(a + b)
... elif op == '-':
...     print(a - b)
... elif op == '*':
...     print(a * b)
... elif op == '/':
...     print(a / b)
... else:
...     print("Invalid operator")
... 
SyntaxError: multiple statements found while compiling a single statement
