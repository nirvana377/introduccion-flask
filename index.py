from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/formu")
def formu():
    return render_template("formu.html")

@app.route("/tabla")
def tabla():
    return render_template("tabla.html")

if __name__ == "__main__":
    app.run(debug=True)
