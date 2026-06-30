from fastapi.testclient import TestClient

from src.app import app, activities


def test_unregister_participant_removes_email():
    client = TestClient(app)
    activity_name = "Chess Club"
    activity = activities[activity_name]
    original_participants = list(activity["participants"])
    email_to_remove = original_participants[0]

    response = client.delete(
        f"/activities/{activity_name}/signup",
        params={"email": email_to_remove},
    )

    assert response.status_code == 200
    assert email_to_remove not in activity["participants"]
    assert len(activity["participants"]) == len(original_participants) - 1

    activity["participants"] = original_participants
