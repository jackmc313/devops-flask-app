from flask import Flask
import redis, json, time
app = Flask(__name__)

r = redis.Redis(host='the-redis-server', port=6379, decode_responses=True)

@app.route('/')
def say_hello():
    data = r.get('home')
    if data:
        data = json.loads(data)
        if time.time() - data['time'] <= 600:
            return data['html']

    html = "<h1>Welcome to my Flask app</h1>"
    r.set('home', json.dumps({'html': html, 'time': time.time()}))
    return html


@app.route('/about')
def about():
    data = r.get('about')
    if data:
        data = json.loads(data)
        if time.time() - data['time'] <= 600:
            return data['html']


    html = "<h1>About us</h1>"
    r.set('about', json.dumps({'html': html, 'time': time.time()}))
    return html


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

