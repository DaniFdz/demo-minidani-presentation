"""
Flask Task Manager API
Basic skeleton - features to be implemented
"""
from datetime import datetime, timezone
from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return {'message': 'Task Manager API - Ready for development'}


@app.route('/health')
def health():
    """Health check endpoint returning status and UTC timestamp."""
    return {
        'status': 'ok',
        'timestamp': datetime.now(timezone.utc).isoformat()
    }


if __name__ == '__main__':
    app.run(debug=True)
