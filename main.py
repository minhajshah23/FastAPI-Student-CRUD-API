from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator

app = FastAPI()
 
stuData = []

class User(BaseModel):
    id: int
    name: str
    age: int
    grade: str

    @field_validator('age')
    @classmethod
    def validAge(cls, value):
        if value < 0:
            raise ValueError(f'{value} is not a valid age')
        return value

@app.get('/')
def home():
    return {'Message' : 'This is a home page'}


@app.post('/setdata')
def setData(newUser: User): 
    stuData.append(newUser)
    return stuData

@app.get('/getdata')
def getData():
    return stuData


@app.get('/getdatabyid/{id}')
def getStudentbyId(id: int):
    for item in stuData:
        if item.id == id:
             return{
                'Message' : f'Student on id {id}',
                'data' : item
            }
    raise HTTPException (status_code=404, detail="Id is not availble in student data List")

@app.delete('/deletedatabyid/{id}')
def deleteStudentById(id: int):

    for student in stuData:
        if student.id == id:
            stuData.remove(student)
            return {
                'Message' : 'Student data deleted',
                'data' : student
                }

    raise HTTPException (status_code=404, detail="Id is not availble in student data List")

@app.put('/updatedatabyid/{id}')
def updateStudentById(id: int, newdata:User):
    for item in stuData:
        if item.id == id:
            item.name = newdata.name
            item.age = newdata.age
            item.grade = newdata.grade
            
            return {
                'message': f'user at {id} updated',
                'data': item
            }
    raise HTTPException (status_code=404, detail="Id is not availble in student data List")

