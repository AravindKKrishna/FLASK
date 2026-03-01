from flask import Flask, render_template

app = Flask(__name__)

@app.route('/home')
def home():
    return render_template('index.html')


#dynamic url
@app.route('/<name>')
def home1(name):
    return render_template('about.html',n1=name)


#
@app.route('/<int:num1>')
def home2(num1):
    return render_template('about.html',n1=num1)


if __name__ == "__main__":
    app.run(debug=True)