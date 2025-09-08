from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
# Create the Flask application instance
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://myuser:mypassword@localhost:5432/mydatabase'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False # Recommended to disable for performance
db = SQLAlchemy(app)

# Porfolio DataBase:
class Portfolio_Data(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    category_name = 
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

def __repr__(self):
    return '<User %r>' % self.username
# Define a simple route
@app.route("/")
def home():
    return render_template("index.html")  # looks for templates/index.html

@app.route("/about")
def about():
    return render_template("about.html")  # looks for templates/index.html


@app.route("/resume")
def resume():
    return render_template("resume.html")  # looks for templates/index.html

@app.route("/portfolio")
def portfolio():
    return render_template("portfolio.html")  # looks for templates/index.html

@app.route("/portfolio-details")
def portfolio_details():
    return render_template("portfolio-details.html")  # looks for templates/index.html

if __name__ == "__main__":
    app.run(debug=True)  # debug=True auto reloads when code changes
