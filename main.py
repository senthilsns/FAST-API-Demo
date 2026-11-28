# This is a sample Python script.
from typing import reveal_type

from fastapi import FastAPI , HTTPException
from course_service import courses
from pydantic import BaseModel, Field, EmailStr
import student_repo
app = FastAPI()

base_path = "/api/v1"


class User(BaseModel):
    username: str = Field(...,min_length=3, max_length=20)
    email: EmailStr = Field(...)
    # @field_validator("email")
    # @classmethod
    # def check_company_domain(cls, v: str) -> str:
    #     if not v.endswith("@gmail.com"):
    #         raise ValueError("Must be a gmail address")
    #     return v

@app.get("/welcome")
def welcome_msg():
    return {
        "message": "Welcome to FastAPI"
    }

@app.get("/greet")
def greet_msg():
    return {
        "message": "Greetings from Senthil"
    }


@app.get("/courses")
def get_courses():
    return  courses



# PATH PARAMETER
@app.get("/courses/{course_id}")
def course_by_id(course_id:int):
   course = courses.get(course_id)

   if course is None:
       raise HTTPException(
           status_code = 400,
           detail = "Course Not Found"
       )
   return course


# QUERY PARAMETER
@app.get("/course")
def course_by_id(course_id:int):
    course = courses.get(course_id)
    if course is None:
        raise HTTPException(
            status_code = 400,
            detail = "Course Not Found"
        )
    return course
@app.get(f"{base_path}/users")
def get_user_details():
    return  student_repo.get_users()

@app.post(f"{base_path}/insertUser",status_code=201)
def create_user(user:User):
    return  student_repo.insert_user(user)

@app.put(f"{base_path}/user/{{user_id}}/updateUser")
def update_user(user_id: int, user: User):
    return student_repo.update_user(user_id, user)

@app.delete(f"{base_path}/user/{{user_id}}/deleteUser")
def delete_user(user_id: int):
    return  student_repo.delete_user(user_id)