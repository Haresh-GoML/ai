from tests.test_data import (
    VALID_TICKET,
    UPDATE_TICKET,
    INVALID_TICKET_PRIORITY,
)


# ==========================
# Happy Path Test Cases
# ==========================

def test_update_ticket_success(client):

    create_response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    ticket_id = create_response.json()["id"]

    response = client.put(
        f"/tickets/{ticket_id}",
        json=UPDATE_TICKET,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == UPDATE_TICKET["title"]
    assert data["priority"] == UPDATE_TICKET["priority"]
    assert data["status"] == UPDATE_TICKET["status"]
    assert data["assignee"] == UPDATE_TICKET["assignee"]


def test_update_ticket_title_only(client):

    create_response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    ticket_id = create_response.json()["id"]

    payload = {
        "title": "Updated Title",
    }

    response = client.put(
        f"/tickets/{ticket_id}",
        json=payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Updated Title"


def test_update_ticket_priority_only(client):

    create_response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    ticket_id = create_response.json()["id"]

    payload = {
        "priority": "low",
    }

    response = client.put(
        f"/tickets/{ticket_id}",
        json=payload,
    )

    assert response.status_code == 200

    assert response.json()["priority"] == "low"


# ==========================
# Failure Test Cases
# ==========================

def test_update_ticket_not_found(client):

    response = client.put(
        "/tickets/999",
        json=UPDATE_TICKET,
    )

    assert response.status_code == 404


def test_update_ticket_invalid_priority(client):

    create_response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    ticket_id = create_response.json()["id"]

    response = client.put(
        f"/tickets/{ticket_id}",
        json=INVALID_TICKET_PRIORITY,
    )

    assert response.status_code == 422


def test_reopen_closed_ticket(client):

    create_response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    ticket_id = create_response.json()["id"]

    client.put(
        f"/tickets/{ticket_id}",
        json={
            "status": "closed",
        },
    )

    response = client.put(
        f"/tickets/{ticket_id}",
        json={
            "status": "open",
        },
    )

    assert response.status_code == 400


# ==========================
# Edge Test Cases
# ==========================

def test_update_with_empty_payload(client):

    create_response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    ticket_id = create_response.json()["id"]

    response = client.put(
        f"/tickets/{ticket_id}",
        json={},
    )

    assert response.status_code == 200


def test_update_same_values(client):

    create_response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    ticket_id = create_response.json()["id"]

    response = client.put(
        f"/tickets/{ticket_id}",
        json=VALID_TICKET,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == VALID_TICKET["title"]
    assert data["priority"] == VALID_TICKET["priority"]


def test_update_assignee_only(client):

    create_response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    ticket_id = create_response.json()["id"]

    payload = {
        "assignee": "Haresh",
    }

    response = client.put(
        f"/tickets/{ticket_id}",
        json=payload,
    )

    assert response.status_code == 200

    assert response.json()["assignee"] == "Haresh"