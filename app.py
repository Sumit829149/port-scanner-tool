from flask import Flask, render_template, request
from scanner import scan_ports


app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/scan", methods=["POST"])
def scan():

    ip = request.form["ip"].strip()
    start_port = int(request.form["start_port"])
    end_port = int(request.form["end_port"])

    print(f"\nScanning request received for: {ip}")

    result = scan_ports(ip, start_port, end_port)

    return render_template(
        "result.html",
        ip=ip,
        start_port=start_port,
        end_port=end_port,
        ports=result
    )


if __name__ == "__main__":
    app.run(debug=True)