from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"



    from flask import Flask, render_template
import pymysql

app = Flask(__name__)

def db():
    return pymysql.connect(
        host="localhost",
        user="mohamed",
        password="khadar123",
        database="eksamen",
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route("/")
def hjem():
    conn = db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM clicker")
    rows = cur.fetchall()
    conn.close()
    return render_template("index.html", rows=rows)

app.run(debug=True, )