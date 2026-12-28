from fastapi import APIRouter
from typing import List, Dict, Any
from src.models.reminder import Reminder
from src.db.in_memory_store import list_of_reminders

reminder_router = APIRouter(prefix="/reminders", tags=["reminders"])

@reminder_router.get("/")
def get_reminder() -> dict[str, Any]:
    """Get all the reminders"""
    return{"Message": "List all the existing reminders",
           "data":list_of_reminders
    }


# #using filter function to get specific alarm
# @reminder_router.get("/{reminder_id}")
# def get_specific_alarm(reminder_id:str)-> Reminder:
#     """Get a specific reminder by ID"""
#     filtered_reminders = list(filter(lambda current_reminder: current_reminder.id==reminder_id, list_of_reminders))[0]
#     return filtered_reminders

@reminder_router.get("/{reminder_id}")
def get_specific_alarm(reminder_id:str)-> Reminder:
    for reminder in list_of_reminders:
        if reminder_id == reminder_id:
             return reminder
    return {"Message":"Reminder not found"}


#create new reminder
@reminder_router.post("/")
def create_reminder(recieved_reminder_object: Reminder):
    list_of_reminders.append(recieved_reminder_object)
    return{
        "Message": "Reminder created successfully",
        "data": recieved_reminder_object.model_dump_json()
    }



#delete alarm
@reminder_router.delete("/{reminder_id}")
async def delete_reminder(reminder_id:str):
    """Delete a reminder"""
    for reminder in list_of_reminders:
        if reminder_id == reminder_id:
            deleted_reminder= list_of_reminders.remove(reminder)
            return {"message": "Reminder deleted", "data": deleted_reminder}
    return {"message": "Reminder not found"}



#update existing alarm
@reminder_router.put("/{reminder_id}")
async def update_alarm(reminder_id:str, updated_reminder: Reminder):
    """Update exesting reminder"""
    for reminder in list_of_reminders:
        if reminder_id==reminder_id:
            reminder.title=updated_reminder.title
            reminder.time=updated_reminder.time
            return {"message": "Reminder updated", "data": updated_reminder}
    return {"message": "Reminder not found"}








