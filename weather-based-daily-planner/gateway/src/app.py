from flask import Flask
from routes.index import gateway_routes  # Import the correct Blueprint name

app = Flask(__name__)
app.register_blueprint(gateway_routes)  # Register the Blueprint

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)  # Ensure port is 5000