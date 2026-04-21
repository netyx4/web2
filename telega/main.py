from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import select
import flask_login, datetime, random, string

from flask_login import login_user, current_user
app = Flask(__name__)

app.secret_key = "3.14159265358979323846264338327950288419716939937510"

login_manager = flask_login.LoginManager()
login_manager.init_app(app)

from werkzeug.security import generate_password_hash, check_password_hash
from models import users,tovar,pokupki,db,temp_info

import smtplib
from email.mime.text import MIMEText

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
website_url = "127.0.0.1:5000"

@login_manager.user_loader
def load_user(user):
    return users.query.get(int(user))

@app.route('/')
def main():
    login_status = False
    if current_user.is_authenticated:
        login_status = True
    return render_template("main.html", login_status=login_status)

@app.route('/login', methods=["GET","POST"])
def login(): 
    error = ""
    if request.method == "POST":
       
        email = request.form["acc_email"]
        password = request.form["acc_password"]
        
        if email not in [row.email for row in users.query.with_entities(users.email).all()]:
            error = "Email not in use"
            return render_template("login.html", error=error)
        user = users.query.filter_by(email=email).first() 
        if not check_password_hash(user.password, password):
            error = "Wrong pasword"
            return render_template("login.html", error=error)

        login_user(user, remember=True)
        return render_template("main.html", login_status=True)
    return render_template("login.html", error=error) 

@app.route('/register', methods=["GET","POST"])
def register():
    error = ""
    if request.method == "POST":
        print("zdfgdzfg")

        username = request.form["acc_username"]
        birthday = request.form["acc_birthday"]
        email = request.form["acc_email"]
        password = request.form["acc_password"]
        password2 = request.form["acc_password_verification"]
        
        if email in [row.email for row in users.query.with_entities(users.email).all()]:
            error = "Email already in use"
            return render_template("register.html", error=error)
        if password != password2:
            error = "Passwords do not match"
            return render_template("register.html", error=error)
        
        num = ''.join(random.choice(string.ascii_letters) for i in range(8))
        

        new_user = users(username=username, email=email, date_birth1=datetime.datetime.strptime(birthday, '%Y-%m-%d'), date_reg=datetime.datetime.now(), password=generate_password_hash(password, method='sha256'), verified=False, verification_number=num)
        db.session.add(new_user)
        db.session.commit()   
        
        msg = MIMEText(f"http://{website_url}/verify/{num}")
        x = users.query.filter_by(email=email).first()
        x.verification_number = num
        db.session.commit()
     
        msg["Subject"] = "Verification" 
        msg["From"] = "xxloremipsumdolorsitametxx@gmail.com"
        msg["To"] = email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login("xxloremipsumdolorsitametxx@gmail.com","xixs wcqu wmst cmcs")
            server.send_message(msg)
            
        
            
    return render_template("register.html", error=error)

@app.route('/verify/<element>',methods=["GET","POST"])
def verify(element):
    message=""
    try:
        users.query.filter_by(verification_number=element).first().verified = True
        db.session.commit() 
        message = "You are now verified"
    except:
        message = "Something went wrong"
    return render_template("verification.html", message=message)

@app.route('/new_email/<element>',methods=["GET","POST"])
def new_email(element):
    message=""
    try:
        if temp_info.new_email not in [row.email for row in users.query.with_entities(users.email).all()]:
            user = users.query.filter_by(verification_number=element).first()
            user.email = temp_info.new_email
            
            d = temp_info.delete().where(temp_info.user.id == user.id)
            d.execute()
            db.session.commit() 
            message = "You have changed your email addres"
    except:
        message = "Something went wrong"
    return render_template("verification.html", message=message)
@app.route('/user',methods=["GET","POST"])
def user():
    error = ""
    if current_user.is_authenticated:
        user = users.query.filter_by(username=current_user.username).first() 
        if request.method == "POST":
            acc_email = request.form.get("acc_email")
            acc_password = request.form.get("acc_password")
            acc_password2 = request.form.get("acc_password_verify")
            acc_birthday = request.form.get("acc_birthday")
            if acc_birthday != None:
                user.date_birth1 = datetime.datetime.strptime(acc_birthday, '%Y-%m-%d')
            elif acc_email != None:
                if acc_email not in [row.email for row in users.query.with_entities(users.email).all()]:
                    num = ''.join(random.choice(string.ascii_letters) for i in range(8))
                    msg = MIMEText(f"http://website_url/new_email/{num}")
                    user.verification_number = num
                    temp_info(user_id=user.id, new_email=acc_email)
                    db.session.commit()
                    
                    msg["Subject"] = "Email change" 
                    msg["From"] = "xxloremipsumdolorsitametxx@gmail.com"
                    msg["To"] = acc_email
                    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                        server.login("xxloremipsumdolorsitametxx@gmail.com","xixs wcqu wmst cmcs")
                        server.send_message(msg)
            elif acc_password != None:
                if acc_password != acc_password2:
                    error = "Passwords do not match"
                else:
                    user.password = generate_password_hash(acc_password, method='sha256')
            db.session.commit()
        username = user.username
        email = user.email
        date_birth1 = user.date_birth1

        return render_template("user.html", error=error, username=username, email=email, date_birth1=date_birth1)
    else:
        error = "You are currently not logged in"
    return render_template("user.html", error=error)


def short_description(text):
    try:
        return text[:40+text[40:].find(" ")] + "..."
    except:
        return text


@app.route('/tovar1',methods=["GET","POST"])
def tovar1():
    #("name","type_tovar", "price","img","desription","dop_info","availeble")
    x = [i for i in tovar.query.filter_by(type_tovar=1).all()]
    x = [{"id": "1"+str(i), "name": x[i].name, "img": x[i].img, "description": x[i].description, "short_description": short_description(x[i].description)} for i in range(len(x))]
    return render_template("tovar1.html", x=x)
"""
@app.route('/tovar2')
def tovar2():
    return render_template("tovar2.html")

@app.route('/tovar3')
def tovar3():
    return render_template("tovar3.html")

@app.route('/tovar4')
def tovar4():
    return render_template("tovar4.html")
"""
@app.route('/tovar/<element>',methods=["GET","POST"])
def tovar_page(element):
    x = tovar.query.filter_by(type_tovar=int(element[0]), id=int(element[1:]))[0]
    x = {"id": element,"name": x.name, "short_description": short_description(x.description), "description": x.description, "price": x.price, "img": x.img, "dop_info": x.dop_info}
    
    return render_template("tovar.html", x=x)

@app.route('/basket')
def basket():
    cookies = list(request.cookies.keys())
    spisok = []
    for i in range(len(cookies)):
        x = tovar.query.filter_by(type_tovar=int(cookies[i][0]), id=int(cookies[i][1:]))[0]
        spisok.append({"id": cookies[i],"name": x.name, "short_description": short_description(x.description), "description": x.description, "price": x.price, "img": x.img, "dop_info": x.dop_info})

    return render_template("basket.html", x=spisok)

@app.route('/buy')
def buy():
    return render_template("buy.html")

@app.route('/confirm')
def confirm():
    return render_template("confirm.html")

@app.route('/deny')
def deny():
    return render_template("deny.html")



if __name__ == '__main__':
    app.run()






















































