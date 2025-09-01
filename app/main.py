from fastapi import FastAPI
from routes import user_routes, transaction_routes,wallet_routes
from database import engine, Base
import models

Base.metadata.create_all(bind=engine)

fast = FastAPI()

fast.include_router(user_routes.router)
fast.include_router(transaction_routes.router)
fast.include_router(wallet_routes.router)

@fast.get("/")
def read_root():
    return {"message": "Welcome to the User and Transaction Management API"}

# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(fast, host="127.0.0.1", port=8000, reload=True)
