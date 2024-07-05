from flask import *
from database import *
import uuid
public=Blueprint('public',__name__)

@public.route('/')
def index():
    data={}
    qry="select * from offer"
    data['offer']=select(qry)
    return render_template('index.html',data=data)
@public.route('/logout',methods=['get','post'])
def logout():   
    session.clear() 
    return redirect(url_for('public.login'))

@public.route('/login',methods=['get','post'])
def login():
    if 'login' in request.form:
        uname=request.form['uname']
        paswd=request.form['paswd']
        qry="select * from login where username='%s' and `password` ='%s' "%(uname,paswd)
        det=select(qry)      
        if det:#checking does the data of user found or not
            session['lid']=det[0]['login_id']
            if det[0]['usertype']=="admin": 
                 flash('Loged in Successfully')
                 return redirect(url_for("admin.admin_home"))
            elif det[0]['usertype']=="user": 
                 q="SELECT * FROM `user` WHERE `login_id`='%s'"%(session['lid'])
                 ress=select(q)
                 if ress:
                    session['uid']=ress[0]['user_id']
                 flash('Loged in Successfully')
                 return redirect(url_for("user.user_home")) 
                  
        else:
            flash('Not Found')  
    return render_template('login.html')


@public.route('/user_reg',methods=['get','post'])
def reg():
    if 'signup' in request.form:
        fname=request.form['first_name']
        lname=request.form['last_name']
        place=request.form['place']
        phone=request.form['phone']
        email=request.form['email']
        uname=request.form['uname']
        paswd=request.form['paswd']
        hname=request.form['house_name']
        pin=request.form['pincode']
        qry="insert into login values(null,'%s','%s','user')"%(uname,paswd)
        lid=insert(qry)
        qry="insert into user values(null,'%s','%s','%s','%s','%s','%s','%s','%s')"%(fname,lname,place,phone,email,hname,pin,lid)
        id=insert(qry)  
        if id:  
            flash('Registered Successfully You can login now') 
            return redirect(url_for('public.login'))
    return render_template('userreg.html')

    