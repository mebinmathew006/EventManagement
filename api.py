from flask import *
from database import *
api=Blueprint(__name__,'api')

@api.route('/login',methods=['get','post'])
def login():
    data={}
    uname=request.args['uname']
    paswd=request.args['pass']
    qry="select * from login where username='%s' and `password` ='%s' "%(uname,paswd)
    det=select(qry)      
    if det:#checking does the data of user found or not
        session['lid']=det[0]['login_id']
        data['data']=det
        data['status']='success'
        if det[0]['usertype']=="user": 
                q="SELECT * FROM `user` WHERE `login_id`='%s'"%(session['lid'])
                ress=select(q)
                if ress:
                    data['uid']=ress[0]['user_id']      
    else:
         data['status']='failed'
    return str(data)

@api.route('/items',methods=['get','post'])
def view_items():
    data={}
    qry="SELECT * FROM `items` INNER JOIN `categories` USING(`category_id`)"
    ss=select(qry)
    if ss:
        data['data']=ss
        data['status']="success"
    else:
        data['status']="failed"
    return str(data) 



@api.route('/view_review',methods=['get','post'])
def view_review():
    data={}
    item_id=request.args['item_id']
    # data['aaa']=0
    data['add']=0
    qry="SELECT * FROM `review` WHERE item_id='%s'"%(item_id)
    data['review']=select(qry)
    qry="SELECT * FROM `event_master` INNER JOIN `event_child` USING(`event_master_id`) WHERE `event_master`.`status`='paid' and `event_master`.`user_id`='%s' AND `event_child`.`item_id`='%s'"%(session['uid'],item_id)
    dets=select(qry)
    if dets:
            data['add']=1
    if data['review']:
        data['status']="success"
    else:
        data['status']="failed"
    return str(data)    

   

@api.route('/add_item_to_cart',methods=['get','post'])
def add_item_to_cart():
    data={}
    item_id=request.args['item_id']
    user_id=request.args['user_id']
    amot=request.args['amot']
    qry="SELECT * FROM `event_master` WHERE (user_id='%s' AND `status`='pending')"%(user_id)
    det=select(qry)
    if det:
        or_id=det[0]['event_master_id']
        qry="select * from event_child where item_id='%s' and event_master_id='%s'"%(item_id,or_id)
        det=select(qry)
        if det:
            data['status']="already_added"
        else:    
            qry="INSERT INTO `event_child` VALUES(NULL,'%s','%s','%s')"%(or_id,item_id,amot)
            qq=insert(qry)
            if qq:
                data['status']="success"
            else:
                data['status']="failed"
    else:   
        qry="INSERT INTO `event_master` VALUES(NULL,'%s',null,NULL,'pending',null)"%(user_id) 
        or_id=insert(qry)
        qry="INSERT INTO `event_child` VALUES(NULL,'%s','%s','%s')"%(or_id,item_id,amot)
        qq=insert(qry)
        if qq:
            data['status']="success"
        else:
            data['status']="failed"
    return str(data)       



    
@api.route('/registration',methods=['get','post'])
def reg():
    data={}
    fname=request.args['first_name']
    lname=request.args['last_name']
    place=request.args['place']
    phone=request.args['phone']
    email=request.args['email']
    uname=request.args['uname']
    paswd=request.args['paswd']
    hname=request.args['house_name']
    pin=request.args['pincode']
    qry="insert into login values(null,'%s','%s','user')"%(uname,paswd)
    lid=insert(qry)
    qry="insert into user values(null,'%s','%s','%s','%s','%s','%s','%s','%s')"%(fname,lname,place,phone,email,hname,pin,lid)
    id=insert(qry)  
    if id:  
        data['status']='success'
    else:
         data['status']='failed'
    return str(data)    

@api.route('/user_view_selected_events',methods=['get','post'])
def user_view_selected_events():
    data={}
    user_id=request.args['user_id']
    qry="SELECT * FROM `event_child` INNER JOIN `event_master` USING(`event_master_id`)  INNER JOIN `items` USING(`item_id`) WHERE (`event_master`.`status`='pending') AND `event_master`.user_id='%s'"%(user_id)
    det=select(qry)
    amnt=0
    data['all']=det  
    if det:
        session['event_master_id']=det[0]['event_master_id']
        for i in det:
            amnt=int(amnt)+int(i['amount'])
        q="select * from offer"    
        res=select(q)
        if res:
            offer=[]
            for i in res:
                if amnt>=i['offer_amount']:
                    offer.append(i['offer_amount'])
                    
            if len(offer) > 0:       
                offer_amount=int(max(offer))
                q="select offer_discount_amount from offer where offer_amount='%s' "%(offer_amount)
                re=select(q)
                data['total']=amnt-int(re[0]['offer_discount_amount'])
                
                # data['total']=amnt-int(re[0]['offer_discount_amount'])
            else:
                data['total']=amnt
        
    else:
        flash("Select Some Items") 
    if dets:
            data['add']=0
    if data['review']:
        
        data['status']="success"
    else:
        data['status']="failed"
    return str(data)    