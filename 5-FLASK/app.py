from flask import Flask
'''
This code creates an instance of the Flask class,
which acts as the Web Server Gateway Interface (WSGI) application.
'''
# WSGI application
app=Flask(__name__)

@app.route("/")
def welcome():
    return "Welcome to this web page. The page is good"
@app.route("/index")
def index():
    return "Fuck up."

if __name__=="__main__":
    app.run(debug=True)        #debug=True automatically update the things in terminal

