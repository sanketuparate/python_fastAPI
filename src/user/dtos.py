# data transfer objects(dtos)
from pydantic import BaseModel

class UserSchema(BaseModel):
    name: str
    username: str
    email: str
    password: str

class UserResponseSchema(BaseModel):
    id: int
    name: str
    username: str
    email: str
    model_config = {"from_attributes": True}
    # hash_password: str


class UserMessageResponseSchema(BaseModel):
    status: str
    data: UserResponseSchema


class LoginResponseSchema(BaseModel):
    status: str
    data: UserResponseSchema
    token: str

class LoginSchema(BaseModel):
    username: str
    password: str
    