# API : register (Đăng ký)

# Đầu vào : request (username , password , email)

from pydantic import BaseModel

class RegisterRequest(BaseModel): 
    username : str 
    password : str
    email : str

class RegisterRespone(BaseModel): 
    message : str


class RegisterLogin(BaseModel): 
    username : str 
    password : str
    pass 

class LoginRespone(BaseModel): 
    message : str 
    access_token : str
    type_token : str
