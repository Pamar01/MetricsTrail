from pydantic import BaseModel, EmailStr

class usercreate(BaseModel):
    email:EmailStr
    password: str
    full_name: str |None=None


class userlogin(BaseModel):
    email:EmailStr
    password: str

class userResponse(BaseModel):
    id: int
    email: EmailStr
    full_name: str |None

    model_config={
        "from_atributes":True
    }