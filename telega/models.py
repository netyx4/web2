from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
db=SQLAlchemy()

class users(UserMixin,db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(30),nullable=False)
    password=db.Column(db.String(50),nullable=False)
    email=db.Column(db.String(50),nullable=False)
    date_reg=db.Column(db.DateTime,nullable=False)
    date_birth1=db.Column(db.DateTime,nullable=False)
    verification_number=db.Column(db.String,nullable=True)
    verified=db.Column(db.Boolean,nullable=False)

class tovar(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    type_tovar=db.Column(db.String(50),nullable=False)
    name=db.Column(db.String(50),nullable=False)
    price=db.Column(db.Integer,nullable=False)
    img=db.Column(db.String(50),nullable=False)
    description=db.Column(db.String(1000),nullable=False)
    dop_info=db.Column(db.String(100),nullable=False)
    availeble=db.Column(db.Boolean,nullable=False)
    
class pokupki(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    user_id=db.Column(db.Integer,db.ForeignKey('users.id'),nullable=False)
    users=db.relationship("users",backref=db.backref('pokupki',lazy=True))
    tovar_id=db.Column(db.Integer,db.ForeignKey('tovar.id'),nullable=False)
    tovar=db.relationship("tovar",backref=db.backref('pokupki',lazy=True))
    date_purchase=db.Column(db.DateTime,nullable=False)
    confirm_admin=db.Column(db.Boolean,nullable=False)
    confirm_user=db.Column(db.Boolean,nullable=False)

class temp_info(db.Model):
    id=db.Column(db.Integer, primary_key=True)  
    user_id=db.Column(db.Integer,db.ForeignKey('users.id'),nullable=False)
    users=db.relationship("users",backref=db.backref('temp_info',lazy=True))
    new_email=db.Column(db.String(50),nullable=False)
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    