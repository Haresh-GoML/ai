import pytest

from tests.test_data import (
    VALID_TICKET,
    SECOND_TICKET,
    LOW_PRIORITY_TICKET,
    INVALID_TICKET_NO_TITLE,
    INVALID_TICKET_NO_PRIORITY,
    INVALID_TICKET_PRIORITY,
    INVALID_TICKET_SHORT_TITLE,
    INVALID_TICKET_LONG_TITLE,
)


def test_create_ticket_success(client):

    response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == VALID_TICKET["title"]
    assert data["priority"] == VALID_TICKET["priority"]
    assert data["status"] == "open"
    assert "id" in data


@pytest.mark.parametrize(
    "payload",
    [
        SECOND_TICKET,
        LOW_PRIORITY_TICKET,
    ],
)
def test_create_ticket_multiple_success(
    client,
    payload,
):

    response = client.post(
        "/tickets/",
        json=payload,
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == payload["title"]
    assert data["priority"] == payload["priority"]

def test_create_ticket_min_length(client):

    payload = {
        "title": "ABC",
        "priority": "high",
    }

    response = client.post(
        "/tickets/",
        json=payload,
    )

    assert response.status_code == 201

def test_create_ticket_max_length(client):

    payload = {
        "title": "ABCDEFGHIJ",
        "priority": "medium",
    }

    response = client.post(
        "/tickets/",
        json=payload,
    )

    assert response.status_code == 201

def test_create_ticket_without_title(client):

    response = client.post(
        "/tickets/",
        json=INVALID_TICKET_NO_TITLE,
    )

    assert response.status_code == 422

def test_create_ticket_without_priority(client):

    response = client.post(
        "/tickets/",
        json=INVALID_TICKET_NO_PRIORITY,
    )

    assert response.status_code == 422

def test_create_ticket_invalid_priority(client):

    response = client.post(
        "/tickets/",
        json=INVALID_TICKET_PRIORITY,
    )

    assert response.status_code == 422


def test_create_ticket_short_title(client):

    response = client.post(
        "/tickets/",
        json=INVALID_TICKET_SHORT_TITLE,
    )

    assert response.status_code == 422

def test_create_ticket_long_title(client):

    response = client.post(
        "/tickets/",
        json=INVALID_TICKET_LONG_TITLE,
    )

    assert response.status_code == 422