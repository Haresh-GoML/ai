import pytest

from tests.test_data import (
    VALID_TICKET,
    SECOND_TICKET,

)


def test_get_all_tickets_success(client):

    client.post("/tickets/", json=VALID_TICKET)
    client.post("/tickets/", json=SECOND_TICKET)

    response = client.get("/tickets/")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2


def test_get_ticket_by_id_success(client):

    create_response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    ticket_id = create_response.json()["id"]

    response = client.get(f"/tickets/{ticket_id}")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == ticket_id
    assert data["title"] == VALID_TICKET["title"]


def test_get_ticket_after_multiple_creation(client):

    client.post("/tickets/", json=SECOND_TICKET)

    response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    ticket_id = response.json()["id"]

    response = client.get(f"/tickets/{ticket_id}")

    assert response.status_code == 200

    assert response.json()["title"] == VALID_TICKET["title"]

def test_get_ticket_not_found(client):

    response = client.get("/tickets/999")

    assert response.status_code == 404


def test_get_ticket_invalid_id(client):

    response = client.get("/tickets/abc")

    assert response.status_code == 422


def test_get_deleted_ticket(client):

    create_response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    ticket_id = create_response.json()["id"]

    client.delete(f"/tickets/{ticket_id}")

    response = client.get(f"/tickets/{ticket_id}")

    assert response.status_code == 404


def test_get_all_tickets_empty_database(client):

    response = client.get("/tickets/")

    assert response.status_code == 200

    assert response.json() == []


def test_get_ticket_with_large_id(client):

    response = client.get("/tickets/999999999")

    assert response.status_code == 404


def test_get_ticket_boundary_first_id(client):

    create_response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    first_id = create_response.json()["id"]

    response = client.get(f"/tickets/{first_id}")

    assert response.status_code == 200

    assert response.json()["id"] == first_id


