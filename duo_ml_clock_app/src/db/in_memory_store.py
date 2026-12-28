from src.models.alarm import Alarm
from src.models.reminder import Reminder
from typing import List, Any

list_of_alarms: List[Any]=[Alarm(time="7:00 AM", active=True), 
                             Alarm(time="12:00 PM", active=False)]

list_of_reminders: List[Any]=[Reminder(title="Doctor Appointment", time="14:00 PM"), 
                              Reminder(title="Meeting with Team", time="10:00 AM")]