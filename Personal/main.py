from flask import Flask, render_template

# Create the Flask application instance
app = Flask(__name__)

# Define a simple route
@app.route("/")
def home():
    return render_template("index.html")  # looks for templates/index.html

@app.route("/about")
def about():
    return render_template("about.html")  # looks for templates/index.html

if __name__ == "__main__":
    app.run(debug=True)  # debug=True auto reloads when code changes
