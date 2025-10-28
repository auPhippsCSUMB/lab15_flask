from flask import Flask, render_template
from flask_bootstrap import Bootstrap5

# create an instance of Flask
app = Flask(__name__)
bootstrap = Bootstrap5(app)

# route decorator binds a function to a URL
@app.route('/')
def hello():
  return '<p> Kyle P. : YOLO</p>'

@app.route('/austin')
def austin():
  return '<p> Austin P. : GOAT</p>'

@app.route('/pic')
def pic():
  return render_template("cool_template.html")
