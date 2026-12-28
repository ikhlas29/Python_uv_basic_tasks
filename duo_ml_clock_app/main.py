from fastapi import FastAPI
import uvicorn
from src.routes import alarm_router , reminder_router


#app is the request handler
#:
#:
app = FastAPI(title="DuoML Clock App",
              description="A clock application with alarm and reminder features",
              version="1.0.0")

# Routers
app.include_router(alarm_router.alarm_router)    
app.include_router(reminder_router.reminder_router)  

# home endpoint
@app.get("/")
def home():
    return "Welcome to DuoML Clock App API"

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000) 
