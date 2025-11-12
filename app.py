from flask import Flask,render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_templates("index.html")

@app.route("/about")
def about():
    return render_templates("about.html")

@app.route("/index")
def about():
    return render_templates("index.html")

if __name__ == "__main__":
    app.run(debug = true)