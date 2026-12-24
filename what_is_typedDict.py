# 普通字典
user = {
    "name": "Tom",
    "age": 25,
    "is_admin": False
}

# 使用TypedDict, 告诉IDE和python解释器，name字段必须是字符串，age字段必须是整数，is_admin必须是布尔值
from typing import TypedDict
class User(TypedDict):
    name: str
    age: int
    is_admin: bool

# 
user1: User = {
    "name": "Tom",
    "age": 25,
    "is_admin": False
}

