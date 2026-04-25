from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ✅ Correct middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# ✅ Correct class
class ExpressionRequest(BaseModel):
    expression: str

# ✅ API function OUTSIDE class
@app.post("/calculate")
def calculate(data: ExpressionRequest):
    try:
        exp = data.expression.strip()

        if not exp:
            return {"error": "Don't use empty space"}

        exp = exp.replace("^", "**")

        result = eval(exp)

        return {"result": result}

    except Exception:
        return {"error": "Invalid expression"}