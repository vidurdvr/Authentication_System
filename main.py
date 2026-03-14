from fastapi import FastAPI
from app import models, database
from app.routes import auth, users

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Authentication System")

app.include_router(auth.router)
app.include_router(users.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Authentication System"}
