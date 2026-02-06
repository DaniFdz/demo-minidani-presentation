"""
Tests for Flask Task Manager API health endpoint.
"""
from datetime import datetime

import pytest

from app import app


@pytest.fixture
def client():
    """Create a test client for the Flask application."""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestHealthEndpoint:
    """Test suite for the /health endpoint."""

    def test_health_returns_200(self, client):
        """Test that /health endpoint returns HTTP 200 status code."""
        response = client.get('/health')
        assert response.status_code == 200

    def test_health_returns_status_ok(self, client):
        """Test that /health response contains 'status' key with value 'ok'."""
        response = client.get('/health')
        data = response.get_json()
        assert 'status' in data
        assert data['status'] == 'ok'

    def test_health_returns_timestamp(self, client):
        """Test that /health response contains 'timestamp' key."""
        response = client.get('/health')
        data = response.get_json()
        assert 'timestamp' in data
        assert data['timestamp'] is not None

    def test_health_timestamp_is_valid_iso_format(self, client):
        """Test that timestamp is in valid ISO 8601 format."""
        response = client.get('/health')
        data = response.get_json()
        timestamp = data['timestamp']
        
        # Attempt to parse the timestamp - will raise ValueError if invalid
        parsed = datetime.fromisoformat(timestamp)
        assert parsed is not None

    def test_health_response_is_json(self, client):
        """Test that /health endpoint returns JSON content type."""
        response = client.get('/health')
        assert response.content_type == 'application/json'
