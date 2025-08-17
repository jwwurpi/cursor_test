from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello, World!'

@app.route('/hello/<name>')
def hello_name(name):
    return f'Hello, {name}!'

@app.route('/time')
def current_time():
    now = datetime.now()
    return f'Current server time: {now.strftime("%Y-%m-%d %H:%M:%S")}'

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
