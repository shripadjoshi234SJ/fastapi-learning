from fastapi.openapi.utils import status_code_ranges
from pydantic import HttpUrl
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()  # object creation


@app.get("/")  # testing method
def done():
    return {"Message": "Backend is running "}


# declared distionary


@app.get(
    "/student/{stu_id}"
)  # ge t method with parameters 1st is url to access data 2nd student id to take input
def show_student(stu_id: int):  # student id must be in integer
    if (
        stu_id not in students
    ):  # condition to check if the input in  the dictonary or not
        raise HTTPException(
            status_code=404, detail="student id is not in Data"
        )  # raise the exception from the HTTPException class from fastapi package

    return students[stu_id]  # return the student id which is inputed


@app.get("/getdata")
def allshow():
    return students


students = {1: {"Name": "Samay"}, 2: {"Name": "Vedant"}}


class addstudent(BaseModel):
    id: int
    name: str
    age: int


@app.post("/addStudent/{stuid}")
def addStudent(stuid: int, studentdata: addstudent):

    if stuid in students:
        return {"Message": "Student id is in dict"}

    students[stuid] = studentdata.dict()

    return {"Message": "Student added successfully"}


# Put method


@app.put("/update/{stu_id}")
def update(stu_id: int, updatedata: addstudent):

    if stu_id not in students:

        raise HTTPException(status_code=400, detail="Enter correct id")

    students[stu_id] = updatedata.dict()

    return {"Message": "Student data  is updated"}


@app.delete("delete/{stu_id}")
def delete(stu_id: int):

    if stu_id not in students:

        raise HTTPException(status_code=400, detail="Enter correct id")

    del students[stu_id]

    return {"Message": "Student data  is deleted"}