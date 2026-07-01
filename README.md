# SHL AI Assessment Recommender

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python -m uvicorn app.main:app --reload
```

## API

### Health

GET /health

### Chat

POST /chat

Request:

```json
{
  "messages": [
    {
      "role": "user",
      "content": "Hiring a Java developer"
    }
  ]
}
```

The API returns SHL assessment recommendations from the product catalog.