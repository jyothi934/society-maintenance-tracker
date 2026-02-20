from flask import Flask
from flask_cors import CORS

from routes.auth_routes import auth_bp
from routes.resident_routes import resident_bp
from routes.maintenance_routes import maintenance_bp
from routes.payment_routes import payment_bp
from routes.complaint_routes import complaint_bp
from routes.dashboard_routes import dashboard_bp
from routes.admin_routes import admin_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(auth_bp)
app.register_blueprint(resident_bp)
app.register_blueprint(maintenance_bp)
app.register_blueprint(payment_bp)
app.register_blueprint(complaint_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(admin_bp)


# ✅ Add this here
@app.route("/")
def home():
    return "Society Maintenance API Running Successfully 🚀"

if __name__ == "__main__":
    app.run(debug=True)
