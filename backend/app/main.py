from fastapi import FastAPI
from app.routes import routes_test


app = FastAPI()

app.include_router(routes_test.router)

