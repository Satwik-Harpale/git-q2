from flask import Flask
app = Flask(__name__)

@app.route('/About')
def home():
    return "about page"


if __name__ == '__main__':
    app.run(debug=True)