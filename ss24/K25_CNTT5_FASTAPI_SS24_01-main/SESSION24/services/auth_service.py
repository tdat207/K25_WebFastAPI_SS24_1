from sqlalchemy.orm import Session
import schemals 
import models
from utils import security

from fastapi.security import HTTPBearer , HTTPAuthorizationCredentials
from fastapi import Depends , HTTPException
import jwt
FOUND_ACCOUNT = "Tài Khoản Đã Được Lập Trước Đó"
FOUND_EMAIL = "EMail đã tồn tại"
def handel_register_service(from_account : schemals.RegisterRequest , db : Session): 
    # kiểm tra username có tồn tại không 

    user = db.query(models.UserModel).filter(models.UserModel.username == from_account.username).first()
    if user : 
       return FOUND_ACCOUNT
 # kiểm tra email có trùng không 
    email = db.query(models.UserModel).filter(models.UserModel.email == from_account.email).first()
    if email: 
        return FOUND_EMAIL
    #hash_password : băm mật khẩu 
    hash_password = security.hasdle_hash_password(from_account.password)

    new_account = models.UserModel(
        username = from_account.username , 
        email = from_account.email , 
        password = hash_password , 
        role_id = 2 
    )
    db.add(new_account)
    db.commit()
    db.refresh(new_account)

    return new_account
   

    

    # tạo một bản ghi mới UserModel 

    # .add , .commit , .refesh 

    #return 


def handle_login_service(from_account :schemals.RegisterLogin,  db : Session):  
    user = db.query(models.UserModel).filter(models.UserModel.username == from_account.username).first()

    is_correct_password   = security.handel_check_password(from_account.password , user.password)

    # tạo token
    token = security.handle_create_access_token(user.id , user.role.role_name , user.username)

    return token








security_token = HTTPBearer()


def handle_get_data_user(crendials:HTTPAuthorizationCredentials = Depends(security_token)): 
    token = crendials.credentials
    try: 
        payload = jwt.decode(
            token,
            security.SECRET_KEY,
            algorithms=[security.ALGORITHM]
        )

        username = payload.get("username") 
        role_name = payload.get("role_name") 

        return {
            "username" : username , "rolename" : role_name
        }

    except jwt.ExpiredSignatureError: 
        print('AN exception occurred')

class CheckRole:
    def __init__(self, roles: list):
        self.roles = roles

    def __call__(
        self,
        user: dict = Depends(handle_get_data_user)
    ):
        if user["role_name"] not in self.roles:
            raise HTTPException(
                status_code=403,
                detail="Bạn không có quyền truy cập"
            )

        return user
