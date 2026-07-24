from tests.test_data import VALID_TICKET


# ==========================
# Happy Path Test Cases
# ==========================

def test_delete_ticket_success(client):

    create_response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    ticket_id = create_response.json()["id"]

    response = client.delete(
        f"/tickets/{ticket_id}",
    )

    assert response.status_code == 200


# ==========================
# Failure Test Cases
# ==========================

def test_delete_ticket_not_found(client):

    response = client.delete(
        "/tickets/999",
    )

    assert response.status_code == 404


def test_delete_ticket_twice(client):

    create_response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    ticket_id = create_response.json()["id"]

    first_delete = client.delete(
        f"/tickets/{ticket_id}",
    )

    assert first_delete.status_code == 200

    second_delete = client.delete(
        f"/tickets/{ticket_id}",
    )

    assert second_delete.status_code == 404


# ==========================
# Edge Test Cases
# ==========================

def test_deleted_ticket_should_not_be_retrievable(client):

    create_response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    ticket_id = create_response.json()["id"]

    client.delete(
        f"/tickets/{ticket_id}",
    )

    response = client.get(
        f"/tickets/{ticket_id}",
    )

    assert response.status_code == 404


def test_delete_first_ticket(client):

    first = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    second = client.post(
        "/tickets/",
        json={
            "title": "Second Ticket",
            "priority": "low",
        },
    )

    first_id = first.json()["id"]
    second_id = second.json()["id"]

    response = client.delete(
        f"/tickets/{first_id}",
    )

    assert response.status_code == 200

    remaining = client.get(
        f"/tickets/{second_id}",
    )

    assert remaining.status_code == 200


def test_delete_last_ticket(client):

    first = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    second = client.post(
        "/tickets/",
        json={
            "title": "Second Ticket",
            "priority": "low",
        },
    )

    second_id = second.json()["id"]

    response = client.delete(
        f"/tickets/{second_id}",
    )

    assert response.status_code == 200

    remaining = client.get(
        f"/tickets/{first.json()['id']}",
    )

    assert remaining.status_code == 200


def test_get_all_after_delete(client):

    create_response = client.post(
        "/tickets/",
        json=VALID_TICKET,
    )

    ticket_id = create_response.json()["id"]

    client.delete(
        f"/tickets/{ticket_id}",
    )

    response = client.get(
        "/tickets/",
    )

    assert response.status_code == 200
    assert len(response.json()) == 0