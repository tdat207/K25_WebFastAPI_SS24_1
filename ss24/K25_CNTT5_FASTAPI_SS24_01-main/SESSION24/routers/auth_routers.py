from fastapi import APIRouter , Depends 
import schemals
from database import get_db
from sqlalchemy.orm import Session

auth_router = APIRouter(prefix="/auth",tags=["Authentication"])
from services import auth_service
#register

@auth_router.post("/register" , response_model= schemals.RegisterRespone)
def handel_register_account(from_account : schemals.RegisterRequest , db : Session = Depends(get_db)): 
    respone_data = auth_service.handel_register_service(from_account= from_account , db= db)
    return {
        "message" :"Đăng ký tài khoản thành công"
    }

@auth_router.post("/login" , response_model=schemals.LoginRespone)
def handle_login_service(from_account :schemals.RegisterLogin,  db : Session = Depends(get_db) ) : 
    respone_data = auth_service.handle_login_service(from_account= from_account , db= db)
    return {
        "message" :" Đăng nhập thành công",
         "access_token" : respone_data , 
        "type_token" :"bearer"
    }




@auth_router.get("/get_user")
def handle_get_data_user(
    user: dict = Depends(auth_service.handle_get_data_user)
):
    return user

@auth_router.get(
    "/list_all",
    dependencies=[
        Depends(auth_service.CheckRole(["Admin"]))
    ]
)
def handle_get_all_data():
    return {
        "message": "Toàn bộ dữ liệu"
    }