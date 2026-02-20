from fastapi import FastAPI,HTTPException
from datetime import datetime
from pydantic import BaseModel
from math import sqrt

app = FastAPI()

cal_history = []

def add(a,b):
  return a+b 

def subtract(a,b):
  return a-b
  
def multiply(a,b):
  return a*b
  
def divide(a,b):
  if b==0:
    raise HTTPException(status_code=400,detail="Can't divide by Zero.")
  return a/b

def power(a,b):
  return a**b

def modulus(a,b):
  return a%b

def square_root(a,b):
  number = a if a != 0 else b
  if number < 0:
    raise HTTPException(status_code=400,detail="Can't take Square Root of a Negative Number.")
  return sqrt(number)


operations = {
  "+": add,
  "add": add,
  "-": subtract,
  "subtract": subtract,
  "*": multiply,
  "multiply": multiply,
  "/": divide,
  "division": divide,
  "%": modulus,
  "mod": modulus,
  "**": power,
  "power": power,
  "sqrt": square_root
}


@app.get("/")
def home():
  return {"Message":"Simple Calculator App is running"}
  
@app.get("/Calculator")
def operation(first_number: float,second_number: float,operator: str):
  operator = operator.lower()
  
  if operator not in operations:
    raise HTTPException(status_code=400,detail="Invalid Operation.")
    
  result = operations[operator](first_number,second_number)
  calculation_record = {
    "first_number": first_number,
    "second_number": second_number,
    "operator": operator,
    "result": round(result, 2),
    "timestamp": datetime.now().isoformat()
  }

  cal_history.append(calculation_record)

  return calculation_record
  
@app.get("/history")
def history():
  return cal_history