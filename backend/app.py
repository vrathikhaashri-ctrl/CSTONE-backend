from flask import Flask
from routes.api import api_routes
from database.db import create_tables

app = Flask(__name__)
app.register_blueprint(api_routes)

create_tables()

if __name__ == "__main__":
    app.run(debug=True)