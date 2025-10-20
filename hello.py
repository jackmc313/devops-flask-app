from flask import Flask

app = Flask(__name__)

@app.route('/')
def say_hello():
	return '<p>Hello World!, I am a flask app</p>'

@app.route('/about')
def about():
        return '''<p>This app is running on the flask web framework. 
<a href="https://flask.palletsprojects.com/">About flask</a></p>'''

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)

