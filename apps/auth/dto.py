from pydantic import EmailStr, ConfigDict, BaseModel, Field
from datetime import datetime

class UserCreateDto(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=255)

class UserOutDto(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime
    config: ConfigDict(from_attributes=True)

class LoginRequestDto(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=255)

class TokenPairDto(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = 'bearer'

class AccessTokenDto(BaseModel):
    access_token: str
    token_type: str = 'bearer'

class RefreshTokenDto(BaseModel):
    refresh_token: str