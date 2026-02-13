from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
import re

# Задание 1.4 
class User(BaseModel):
    name: str
    id: int

# Задание 1.5 
class UserWithAge(BaseModel):
    name: str
    age: int

# Задание 2.1 
class Feedback(BaseModel):
    name: str
    message: str

# Задание 2.2 
class FeedbackValidated(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="Имя пользователя")
    message: str = Field(..., min_length=10, max_length=500, description="Текст отзыва")
    
    @field_validator('message')
    def validate_message(cls, v):
        forbidden_words = ['крингк', 'рофл', 'вайб']
        v_lower = v.lower()
        for word in forbidden_words:
            if word in v_lower:
                raise ValueError('Использование недопустимых слов')
        return v

# Хранилище данных
feedbacks_db = []