from flask import Flask, request, redirect, url_for, render_template

app = Flask(__name__)

@app.route("/cprof")
def create():
    return render_template('index.html')

@app.route("/display", methods=["POST","GET"])
def display():
    if request.method=="POST":
        fname=request.form['fname']
        lname=request.form['lname']
        sex=request.form['sex']
        stat=request.form['status']
        loc=request.form['location']
    elif request.method=="GET":
        fname=request.args.get('fname')
        lname=request.args.get('lname')
        sex=request.args.get('sex')
        stat=request.args.get('status')
        loc=request.args.get('location')
    return render_template('profile.html', 
                           fname=fname, lname=lname,sex=sex,status=stat,location=loc)


if __name__ == '__main__':
    app.run(debug=True)