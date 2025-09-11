from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
import enum
import psycopg2

# Create the Flask application instance
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:june1234@localhost:5432/postgres'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False # Recommended to disable for performance
db = SQLAlchemy(app)


class Category(enum.Enum):
    WEB_DEVELOPMENT = 'web development'
    GUI_DESKTOP = 'GUI desktop'
    WEB_SCRAPING = 'web scraping'
    GAME = 'game'
    PYTHON_AUTOMATION = 'python automation'
    DATA_SCIENCE = 'data science'
    HTTP_REQUEST_AND_API_REQUEST = 'http and api'
    GUI_AUTOMATION = 'gui automation'
    PYTHON_SCRIPTING = 'python scripting'
    GUI = 'gui'
    
# Porfolio DataBase:
class Portfolio_Data(db.Model):
    __tablename__ = "Portfolio-Info"
    id = db.Column(db.Integer, primary_key=True)
    category_name =  db.Column(db.Enum(Category),nullable =False)
    short_description = db.Column(db.String(80),  nullable=False)
    cover_img = db.Column(db.String(120), unique=True, nullable=False)
    eg_img_1 = db.Column(db.String(120), unique=True, nullable=False)
    eg_img_2 = db.Column(db.String(120), unique=True, nullable=False)
    eg_img_3 = db.Column(db.String(120), unique=True, nullable=False)
    long_description = db.Column(db.String(1000), nullable=False)
    github_repo_url = db.Column(db.String(120), unique=True, nullable=False)
    project_date = db.Column(db.String(120), nullable=False)
    programming_language = db.Column(db.String(120),  nullable=False)

    def __repr__(self):
        return '<Portfolio_Data %r>' % self.category_name
    

new_entry = Portfolio_Data(
            category_name = Category.WEB_DEVELOPMENT,
               short_description = "Created my own personal website",
               cover_img = "static/img/portfolio/coding_pic.jpeg", 
               eg_img_1 = "portfolio-1.webp",
               eg_img_2 = "portfolio-2.webp",
               eg_img_3 = "portfolio-3.webp",
               long_description = " Ut enim ad minima veniam, quis nostrum exercitationem ullam corporis suscipit laboriosam, nisi ut aliquid ex ea commodi consequatur? Quis autem vel eum iure reprehenderit qui in ea voluptate velit esse quam nihil molestiae consequatur, vel illum qui dolorem eum fugiat quo voluptas nulla pariatur?",
               github_repo_url ="google.com",
               project_date = "20/12/2005",
               programming_language ="python")

with app.app_context():
    # db.session.add(new_entry)
            
    # db.session.commit()
    db.create_all()
    
# Define a simple route
@app.route("/")
def home():
    return render_template("index.html")  # looks for templates/index.html

@app.route("/about")
def about():
    return render_template("about.html")  # looks for templates/index.html

@app.route("/contact")
def contact():
    return render_template("contact.html")  # looks for templates/index.html


@app.route("/resume")
def resume():
    return render_template("resume.html")  # looks for templates/index.html

@app.route("/portfolio")
def portfolio():
    project = Portfolio_Data.query.filter_by(id = 1).first()
    return render_template("portfolio.html" , project = project)        # looks for templates/index.html

@app.route("/portfolio-details/<int:id>")
def portfolio_details(id):
    project = Portfolio_Data.query.filter_by(id = id).first()
    return render_template("portfolio-details.html" , project = project)  # looks for templates/index.html

if __name__ == "__main__":
    app.run(debug=True)  # debug=True auto reloads when code changes
