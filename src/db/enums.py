from enum import Enum

from asyncpg.compat import StrEnum
from sqlalchemy import Enum as SAEnum

class UserRole(StrEnum):
    USER = 'USER'
    ADMIN = 'admin'