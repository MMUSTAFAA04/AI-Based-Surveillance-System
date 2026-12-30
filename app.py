from flask import Flask, render_template, Response
import sqlite3
from detector import gen_frames
from datetime import datetime, timedelta


app = Flask(__name__) #this will create web app i.e. roots will bee connected here

@app.route("/")
def index():
    con = sqlite3.connect("logs.db")
    cur = con.cursor()
    cur.execute("SELECT * FROM detections ORDER BY id DESC LIMIT 20")
    rows = cur.fetchall()
    return render_template("index.html", rows=rows)

@app.route("/video_feed")
def video_feed():
    return Response(gen_frames(),
                    mimetype="multipart/x-mixed-replace; boundary=frame")

@app.route("/feed.html")
def feed():
    return render_template("feed.html")

@app.route("/analytics")
def analytics():
    con = sqlite3.connect("logs.db")
    cur = con.cursor()

    # Total detections
    cur.execute("SELECT COUNT(*) FROM detections")
    total = cur.fetchone()[0]

    # Today's detections
    today_date = datetime.now().strftime("%Y-%m-%d")
    cur.execute("SELECT COUNT(*) FROM detections WHERE time LIKE ?", (today_date + "%",))
    today = cur.fetchone()[0]

    # Most common object
    cur.execute("SELECT object, COUNT(*) as c FROM detections GROUP BY object ORDER BY c DESC LIMIT 1")
    row = cur.fetchone()
    common = row[0] if row else "None"

    # Last 24 hours chart
    hours = []
    counts = []

    for i in range(24):
        hour = (datetime.now() - timedelta(hours=(23 - i)))
        hour_str = hour.strftime("%Y-%m-%d %H")

        hours.append(hour.strftime("%H:00"))

        cur.execute("SELECT COUNT(*) FROM detections WHERE time LIKE ?", (hour_str + "%",))
        counts.append(cur.fetchone()[0])

    con.close()

    return render_template(
        "analytics.html",
        total=total,
        today=today,
        common=common,
        hours=hours,
        counts=counts
    )

@app.route("/settings.html")
def settings():
    return render_template("settings.html")





if __name__ == "__main__":
    app.run(debug=True)
