# Flask Task Manager API

A simple REST API for managing tasks.

## Current Status
- Basic project structure
- Health check endpoint implemented
- Test suite with pytest

## Planned Features
- User authentication
- Task CRUD operations
- Database integration

## API Endpoints

### GET /health

Health check endpoint for monitoring and load balancer probes.

**Response:**
- Status Code: `200 OK`
- Content-Type: `application/json`

**Example Response:**
```json
{
    "status": "ok",
    "timestamp": "2026-02-06T10:30:00.123456+00:00"
}
```

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| `status` | string | Always `"ok"` when service is healthy |
| `timestamp` | string | Current UTC time in ISO 8601 format |

**Example Usage:**
```bash
curl http://localhost:5000/health
```

## Testing

### Prerequisites
Install dependencies:
```bash
pip install -r requirements.txt
```

### Running Tests
Run the test suite with pytest:
```bash
pytest
```

For verbose output:
```bash
pytest -v
```

### Test Coverage
The test suite covers:
- Health endpoint returns 200 status code
- Response is valid JSON
- Response contains `status` field with value `"ok"`
- Response contains `timestamp` field
- Timestamp is valid ISO 8601 format
