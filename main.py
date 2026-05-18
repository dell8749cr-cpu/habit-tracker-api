from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Habit Tracker API")

# Define what a Habit looks like
class Habit(BaseModel):
    id: int
    name: str
    frequency: str  # e.g., "Daily", "Weekly"
    completed: bool = False

# In-memory database (resets when the app restarts)
habits_db = [
    {"id": 1, "name": "Drink 3L Water", "frequency": "Daily", "completed": False},
    {"id": 2, "name": "Read 10 pages", "frequency": "Daily", "completed": True}
]

@app.get("/")
def root():
    return {"message": "Welcome to your Habit Tracker API!"}

@app.get("/habits", response_model=List[Habit])
def get_all_habits():
    return habits_db

@app.post("/habits", response_model=Habit)
def create_habit(habit: Habit):
    habits_db.append(habit.dict())
    return habit

@app.put("/habits/{habit_id}", response_model=Optional[Habit])
def toggle_habit(habit_id: int):
    for habit in habits_db:
        if habit["id"] == habit_id:
            habit["completed"] = not habit["completed"]
            return habit
    return None