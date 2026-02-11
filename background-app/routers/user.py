from fastapi import APIRouter, Depends, HTTPException, status, Header
from typing import Optional
from database import db
from pydantic import BaseModel
from auth_utils import AuthHandler

router = APIRouter(prefix="/users", tags=["User"])

class UserBase(BaseModel):
    user_id: str

class UserSignUp(UserBase):
    user_pass: str
    user_name: str

class UserSignIn(UserBase):
    user_pass:str

async def get_current_user(authorization: Optional[str] = Header(None)):
    """
    헤더에서 토큰을 꺼내서 유효한지 검사하는 조수 함수
    성공하면 유저 ID 반환, 실패하면 에러
    """
    if authorization is None:
        raise HTTPException(status_code=401, detail="인증 헤더가 없습니다.")

    try:
        token = authorization.split(" ")[1]
    except IndexError:
        raise HTTPException(status_code=401, detail="토큰 형식이 잘못되었습니다.")

    payload = AuthHandler.decode_token(token)
    if payload is None:
        raise HTTPException(status_code=401, detail="토큰이 만료되었거나 유효하지 않습니다.")

    return payload.get("sub")


@router.post("/signup")
async def signup(user: UserSignUp):
    hashed_password = AuthHandler.get_password_hash(user.user_pass)

    await db.users.insert_one({
        "userId": user.user_id,
        "userPass": hashed_password, # 생 비번 대신 암호문 저장
        "userName": user.user_name
    })
    return {"message": "회원가입 완료"}

@router.post("/signin")
async def signin(user: UserSignIn):
    db_user = await db.users.find_one({"userId": user.user_id})
    if db_user and AuthHandler.verify_password(user.user_pass, db_user["userPass"]):
        access_token = AuthHandler.create_access_token(data={"sub": user.user_id})
        return {
            "access_token": access_token,
            "token_type": "bearer"
        }

    raise HTTPException(status_code=401, detail="아이디 또는 비밀번호가 틀렸습니다.")

@router.delete("/me")
async def delete_account(current_user: str = Depends(get_current_user)):
    """
    Depends(get_current_user)를 통해
    로그인한 사람만 이 함수를 실행할 수 있게 보호
    """
    result = await db.user.delete_one({"userId": current_user})
    if result.deleted_count == 1:
        return {"message": f"{current_user}님, 탈퇴가 완료되었습니다."}
    raise HTTPException(status_code=401, detail="유저를 찾을 수 없습니다.")