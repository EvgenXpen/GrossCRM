from flask import Flask, send_from_directory, render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import socket

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = '127.0.0.1'
    finally:
        s.close()
    return ip

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///service_center.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

@app.route('/favicon.ico')
def favicon():
    return send_from_directory('static', 'favicon.ico', mimetype='image/vnd.microsoft.icon')

@app.route('/apple-touch-icon-120x120-precomposed.png')
def favicon1():
    return send_from_directory('static', 'apple-touch-icon-120x120-precomposed.png', mimetype='image/vnd.microsoft.icon')

@app.route('/apple-touch-icon-120x120.png')
def favicon2():
    return send_from_directory('static', 'apple-touch-icon-120x120.png', mimetype='image/vnd.microsoft.icon')

@app.route('/apple-touch-icon.png')
def favicon3():
    return send_from_directory('static', 'apple-touch-icon.png', mimetype='image/vnd.microsoft.icon')

@app.route("/")
def home():
    return render_template("orders.html")

if __name__ == '__main__':
    ip = get_local_ip()
    port = 5000
    print(f"Сервер доступен в локальной сети по адресу: http://{ip}:{port}")
    app.run(host='0.0.0.0', port=port, debug=True)
