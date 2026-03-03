from flask import Flask, render_template,request
import os
app = Flask(__name__)
app.config['UPLOAD_PATH']='static/images'

@app.route('/home')
def home():
    return render_template('index.html')

@app.route('/register',methods=['POST'])
def register():
    name=request.form['name']
    number=request.form['number']
    email=request.form['email']
    return render_template('register.html',name=name,number=number,email=email)

#dynamic url
@app.route('/<name>')
def home1(name):
    return render_template('about.html',n1=name)


#
@app.route('/<int:num1>')
def home2(num1):
    return render_template('about.html',n1=num1)

@app.route('/upload',methods=['POST'])
def upload():
    file=request.files['file']
    file.save(os.path.join(app.config['UPLOAD_PATH'],file.filename))
    return 'upload sucessfully'

if __name__ == "__main__":
    app.run(debug=True)