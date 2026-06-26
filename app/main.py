from fastapi import FastAPI
from app.api.review import router
app=FastAPI(title='Code Review Agent V2')
app.include_router(router)
