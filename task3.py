from fastapi import FastAPI, HTTPException, Path
from typing import Optional
from pydantic import BaseModel

#create the app
app=FastAPI()

#Student record
students = {
    1:{"name":"Toyeeb", "age":28, "dept":"EEE"},
    2:{"name":"Chris", "age":18, "dept":"ECE"},
    3:{"name":"Ade", "age":48, "dept":"EEC"}
}

class Student(BaseModel):
    name : str
    age : int
    dept : str


class UpdateStudent(BaseModel):
    name:Optional[str]=None
    age:Optional[int]=None
    dept:Optional[str]=None


@app.get('/')
def index():
    return {"student":students}

#Path parameter
@app.get('/student/{std_id}')
def get_a_std(std_id:int = Path(..., title='The ID of the item to get', description='This is the item ID in integer')):
    if std_id not in students:
        raise HTTPException(
            status_code=404, detail=f'student with id-{std_id} not found.'
        )
    return students[std_id] 

# Query parameter
@app.get('/get-student')
def get_by_name(std_name: str):#Optional[str]= Path(..., description='This is the student name to get.')):
    for nm in students.values():
        if std_name==nm.get('name'):
            return nm
    raise HTTPException(
        status_code=404, detail=f'Student record with name {std_name} cannot be found.'
    )

# Post --- add new data
@app.post('/create-std')
def create_std(std_id:int, student : Student):
    if not std_id:
        return {"Error":"Missing Value"}
     
    if std_id not in students:
        students[std_id]=student
        return students[std_id]
               
    if std_id in students:
        return {"Error':'Student ID already existing."}
        
#Query & Path parameter
@app.put('/student/{id}')
def update_std(id:int, student : UpdateStudent):
    try:
        if id not in students:
            raise HTTPException(
                status_code=404, detail=f'Student record of id: {id} not found.'
            )  
        if student.name:
            students[id].name= student.name
        if student.age:
            students[id].age = student.age
        if student.dept:
            students[id].dept = student.dept

        return students[id]
    
    except ValueError:
        return 'No Parameter passed'
    
# Delete data
@app.delete('/remove_data/{id}')
def remove_std(id:int):
    if not id:
        raise TypeError('ID value cannot be None.')
    if id not in students:
        raise HTTPException(
            status_code=404, detail=f'Id {id} value cannot be found.'
            )
    del students[id]
    return students
    
