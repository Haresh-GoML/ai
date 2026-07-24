# tests/test_data.py

VALID_TICKET = {
    "title": "Login",
    "priority": "high"
}

SECOND_TICKET = {
    "title": "Printer",
    "priority": "medium"
}

LOW_PRIORITY_TICKET = {
    "title": "Network",
    "priority": "low"
}


UPDATE_TICKET = {
    "title": "Updated",
    "priority": "medium",
    "status": "closed",
    "assignee": "Haresh"
}


INVALID_TICKET_NO_TITLE = {
    "priority": "high"
}


INVALID_TICKET_NO_PRIORITY = {
    "title": "Login"
}


INVALID_TICKET_PRIORITY = {
    "title": "Login",
    "priority": "urgent"
}


INVALID_TICKET_SHORT_TITLE = {
    "title": "Hi",
    "priority": "high"
}


INVALID_TICKET_LONG_TITLE = {
    "title": "A" * 201,
    "priority": "high",
}