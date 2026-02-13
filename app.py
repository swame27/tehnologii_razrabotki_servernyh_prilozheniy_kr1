from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse, FileResponse
import models
from models import User, UserWithAge, Feedback, FeedbackValidated, feedbacks_db
import os

# Создание экземпляра приложения
app = FastAPI(title="Контрольная работа №1",
              description="Технологии разработки серверных приложений")

# ЗАДАНИЕ 1.1 - Корневой маршрут
@app.get("/")
async def root():
    """
    Возвращает приветственное сообщение
    """
    return {"message": "Добро пожаловать в моё приложение FastAPI"}

# ЗАДАНИЕ 1.2 - HTML страница
@app.get("/html")
async def get_html():
    """
    Возвращает HTML страницу
    """
    if os.path.exists("index.html"):
        return FileResponse("index.html")
    else:
        return JSONResponse(
            status_code=404,
            content={"message": "HTML файл не найден"}
        )

# ЗАДАНИЕ 1.3 - Калькулятор суммы
@app.post("/calculate")
async def calculate(num1: float, num2: float):
    """
    Принимает два числа и возвращает их сумму
    """
    result = num1 + num2
    return {"result": result}

# ЗАДАНИЕ 1.4 - Получение пользователя
# Создание экземпляра пользователя 
my_user = User(name="Блащенко Юрий Евгеньевич", id=1)

@app.get("/users")
async def get_user():
    """
    Возвращает данные о пользователе
    """
    return my_user


# ЗАДАНИЕ 1.5 - Проверка на совершеннолетие
@app.post("/user")
async def check_adult(user: UserWithAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

# ЗАДАНИЕ 2.1 - Обратная связь (базовая)
@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    feedbacks_db.append(feedback)
    return {
        "message": f"Обратная связь получена. Спасибо, {feedback.name}."
    }


# ЗАДАНИЕ 2.2 - Обратная связь с валидацией
@app.post("/feedback/validated")
async def create_feedback_validated(feedback: FeedbackValidated):
    """
    Принимает отзыв с валидацией и сохраняет его
    """
    feedbacks_db.append(feedback)
    return {
        "message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."
    }

# Дополнительный маршрут для просмотра всех отзывов
@app.get("/feedbacks")
async def get_all_feedbacks():
    """
    Возвращает все сохраненные отзывы
    """
    return {"feedbacks": feedbacks_db}
