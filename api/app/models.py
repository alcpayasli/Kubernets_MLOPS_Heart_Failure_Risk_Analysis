from sqlmodel import SQLModel, Field
from typing import Optional

class Prediction(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    Age: float
    Anaemia: str
    CreatininePhosphokinase: float
    Diabetes: str
    EjectionFraction: float
    HighBloodPressure: str
    Platelets: float
    SerumCreatinine: float
    SerumSodium: float
    Sex: str
    Smoking: str
    Time: int
    Prediction: str
    ClientIP: str
    ClientPort: int
    CreatedAt: Optional[str] = Field(default=None, index=True)