from fastapi.testclient import TestClient
from main import app

client=TestClient(app)

class TestAlarms:
    def test_get_alarms(self):
        response = client.get("/alarms")
        assert response.status_code ==200
        data = response.json()
        assert "data" in data
        assert isinstance(data["data"], list)

    
    def test_create_alarm(self):
        new_alarm={"time":"7:45", "active":"True"}
        response=client.post("/alarms/", json=new_alarm)
        assert response.status_code ==200
        data = response.json()
        assert data["Message"]=="Alarm created successfully"