# AI Service Desk

A RESTful backend application built using **FastAPI** that provides Ticket Management APIs for creating, retrieving, updating, filtering, and deleting support tickets.

##  Features

- Create a new support ticket
- Retrieve all tickets
- Filter tickets by status and priority
- Update ticket details using PATCH
- Delete tickets
- Request validation using Pydantic

##  Tech Stack

- Python 3.x
- FastAPI
- Pydantic
- Uvicorn

##  Project Structure

```
ai-service-desk/
│
├── app/
│   ├── api/
│   │   └── tickets.py
│   │
│   ├── schemas/
│   │   └── ticket.py
│   │
│   ├── services/
│   │   └── ticket_service.py
│   │
│   └── main.py
│
├── requirements.txt
└── README.md
```

##  Installation

Navigate to the project

```bash
cd ai-service-desk
```

Create a virtual environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

##  Run the Application

```bash
uvicorn app.main:app --reload
```

Application URL

```
http://127.0.0.1:8000
```

Swagger UI

```
http://127.0.0.1:8000/docs
```


##  API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | /tickets | Create a ticket |
| GET | /tickets | Get all tickets |
| GET | /tickets?status=open | Filter by status |
| GET | /tickets?priority=high | Filter by priority |
| PATCH | /tickets/{ticket_id} | Update a ticket |
| DELETE | /tickets/{ticket_id} | Delete a ticket |

## 📦 Sample Request

### Create Ticket

```json
{
    "title": "Unable to login",
    "priority": "high"
}
```

### Update Ticket

```json
{
    "status": "resolved",
    "assignee": "Haresh"
}
```

