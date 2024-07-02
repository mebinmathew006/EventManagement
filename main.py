from flask import Flask
from public import public
from user import user
from api import api
from admin import admin
app=Flask(__name__)
app.secret_key='lid' #any  variable
app.register_blueprint(user,url_prefix="/user")
app.register_blueprint(admin,url_prefix="/admin")
app.register_blueprint(api,url_prefix='/api')
app.register_blueprint(public)   
app.run(debug=True,port=5008,host='0.0.0.0')