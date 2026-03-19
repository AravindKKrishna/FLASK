from flask import Flask,render_template,request

app = Flask(__name__)

#day - 1
# #normal routing
# @app.route('/')
# def home1():
#     return "Hello Aravind, welcome to Flask!"
# @app.route('/about')
# def about():
#     return "This is my about"
# #dynamic routing
# @app.route('/user/<name>')
# def user(name):
#     return"hello "+str(name)
# @app.route('/')
# def home():
#     return "Welcome to my Flask Data Science journey!"

# # College route
# @app.route('/college')
# def college():
#     return "College of Engineering, Pathanapuram"

# # Goal route
# @app.route('/goal')
# def goal():
#     return "My goal is to become a Data Scientist / ML Engineer"

# @app.route('/square/<int:number>')
# def square(number):
#     return f"Square is {number * number}"


#day - 2
# from flask import Flask, render_template

# app = Flask(__name__)

# @app.route('/')
# def home():
#     return render_template('index.html')

#dyanmic Data
# @app.route('/')
# def home():
#     return render_template('index.html',name="Aravind",role="AI Engineer")

# @app.route('/profile')
# def profile():
#     return render_template('profile.html',val="this is so good hehe")

# if __name__ == "__main__":
#     app.run(debug=True)


#day 3


# @app.route('/')
# def home():
#     return render_template('form.html')

# @app.route('/result',methods=['POST'])
# def result():
#     num=int(request.form['number'])
#     square=num*num
#     return f"square is{square}"
# if __name__ == "__main__":
#     app.run(debug=True)

@app.route('/hi')
def home2():
    return render_template('form2.html')

@app.route('/show',methods=['POST'])
def show():
    num=int(request.form['number1'])
    if num%2==0:
        return "even"
    else:
        return"odd"
if __name__ == "__main__":
    app.run(debug=True)