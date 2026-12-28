from fastapi import APIRouter
from typing import List, Dict, Any
from src.models.alarm import Alarm
from src.db.in_memory_store import list_of_alarms

alarm_router = APIRouter(prefix="/alarms", tags=["alarms"])

@alarm_router.get("/")
def get_alarm() -> dict[str, Any]:
    """Get all the alarms"""
    return{"Message": "List all the existing alarms",
           "data":list_of_alarms
    }


#using for loop to get specific alarm

# @alarm_router.get("/{alarm_id}")
# def get_specific_alarm(alarm:str):
#     """Get a specific alarm by ID"""
#     for alarm in list_of_alarms:
#         if alarm.id == alarm_id:
#             return alarm


#using filter function to get specific alarm
@alarm_router.get("/{alarm_id}")
def get_specific_alarm(alarm_id:str)-> Alarm:
    """Get a specific alarm by ID"""
    filtered_alarm = list(filter(lambda current_alarm: current_alarm.id==alarm_id, list_of_alarms))[0]
    return filtered_alarm


#creating new alarm
@alarm_router.post("/")
async def create_alarm(recieved_alarm_object: Alarm): #Alarm opject
    """Create a new alarm"""
    list_of_alarms.append(recieved_alarm_object)
    return{
        "Message": "Alarm created successfully",
        "data": recieved_alarm_object.model_dump_json()
    }


#delete alarm
@alarm_router.delete("/{alarm_id}")
async def delete_alarm(alarm_id:str):
    """Delete an alarm"""
    for alarm in list_of_alarms:
        if alarm_id == alarm_id:
            deleted_alarm= list_of_alarms.remove(alarm)
            return {"message": "Alarm deleted", "data": deleted_alarm}
    return {"message": "Alarm not found"}



#update existing alarm
@alarm_router.put("/{alarm_id}")
async def update_alarm(alarm_id:str, updated_alarm: Alarm):
    """Update exesting alarm"""
    for alarm in list_of_alarms:
        if alarm_id==alarm_id:
            alarm.time=updated_alarm.time
            alarm.active=updated_alarm.active
            return {"message": "Alarm updated", "data": updated_alarm}
    return {"message": "Alarm not found"}

