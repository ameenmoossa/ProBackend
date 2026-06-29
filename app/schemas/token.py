from pydantic import BaseModel

class Token(BaseModel):
    token: str

class TokenData(BaseModel):
    id: str
    role: str
