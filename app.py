from flask import Flask,redirect,url_for
app=Flask(__name__)
#route
@app.route('/')
def welcome():
    return"Hai AK"
#building URL dynamically
#< > inside this it is treated as string value
@app.route('/sucess/<int:score>')
def sucess(score):
    return "the man is passed in exam" + str(score)

@app.route('/fail/<int:score>')
def fail(score):
    return "the man is failed in exam" + str(score)

#result checker

@app.route('/results/<int:marks>')
def results(marks):
    result=""
    if marks<50:
        return"fail"
    else:
        return"pass"
    # return result
    return redirect(url_for(result,score=marks))



if __name__=='__main__':
    app.run(debug=True)
