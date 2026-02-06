from enum import Enum


class UserRoleEnum(str, Enum):
    USER = "user"
    MANAGER = "manager"
    ADMIN = "admin"

