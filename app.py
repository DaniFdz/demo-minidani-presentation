"""
Flask Task Manager API
Basic skeleton - features to be implemented
"""
from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return {'message': 'Task Manager API - Ready for development'}

if __name__ == '__main__':
    app.run(debug=True)
