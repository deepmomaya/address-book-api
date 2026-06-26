# Address Book API

A minimal REST API for managing addresses with geolocation support.

## Setup & Run

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Open **http://localhost:8000/docs** to explore the API via Swagger UI.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/addresses` | Create an address |
| GET | `/addresses/{id}` | Get an address by ID |
| PUT | `/addresses/{id}` | Update an address |
| DELETE | `/addresses/{id}` | Delete an address |
| GET | `/addresses/nearby` | Find addresses within a distance |

## Nearby Search Query Params

```
GET /addresses/nearby?lat=48.8566&lon=2.3522&distance_km=10
```
