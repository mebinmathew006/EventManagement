from datetime import datetime

from flask import (Blueprint, flash, redirect, render_template, request,
                   session, url_for)
from database import *

user=Blueprint('user',__name__)


@user.route("/user_home")
def user_home():
    return render_template('user_home.html')

@user.route('/user_view_items',methods=['get','post'])
def user_view_items():
    data={}
    qry="SELECT * FROM `items` INNER JOIN `categories` USING(`category_id`)"
    det=select(qry)
    data['all']=det
    if 'action' in request.args:
        action=request.args['action']
        session['item_id']=item_id=request.args['item_id']
        amot=request.args['amot']
    else:
        action=None
    if action=='review':  
        data['aaa']=0
        qry="SELECT * FROM `review` WHERE item_id='%s'"%(item_id)
        data['review']=select(qry)
        qry="SELECT * FROM `event_master` INNER JOIN `event_child` USING(`event_master_id`) WHERE `event_master`.`status`='paid' and `event_master`.`user_id`='%s' AND `event_child`.`item_id`='%s'"%(session['uid'],item_id)
        dets=select(qry)
        if dets:
            data['add']=0
    if action=='add':  
        qry="SELECT * FROM `event_master` WHERE (user_id='%s' AND `status`='pending')"%(session['uid'])
        det=select(qry)
        if det:
            or_id=det[0]['event_master_id']
            qry="select * from event_child where item_id='%s' and event_master_id='%s'"%(item_id,or_id)
            det=select(qry)
            if det:
                flash("You have already added this item to your event")
            else:    
                qry="INSERT INTO `event_child` VALUES(NULL,'%s','%s','%s')"%(or_id,item_id,amot)
                insert(qry)
        else:   
            qry="INSERT INTO `event_master` VALUES(NULL,'%s',null,NULL,'pending',null)"%(session['uid']) 
            or_id=insert(qry)
            qry="INSERT INTO `event_child` VALUES(NULL,'%s','%s','%s')"%(or_id,item_id,amot)
            insert(qry)
    if "sub_review" in request.form:
        review=request.form['review']        
        qry="SELECT * FROM `review` WHERE `user_id`='%s' and item_id='%s' "%(session['uid'],session['item_id'])
        det=select(qry)
        if det:
            review_id=det[0]['review_id']
            q="update review set review='%s' where review_id='%s'"%(review,review_id)
            update(q)
            flash("review Added")
            return redirect(url_for('user.user_view_items')) 
        else:    
            qry="INSERT INTO `review` VALUES(NULL,'%s','%s',NOW(),'%s')"%(review,session['uid'],session['item_id'])
            insert(qry)
            flash("review Added")
            return redirect(url_for('user.user_view_items'))    
    return render_template("user_view_items.html",data=data)

@user.route('/user_view_selected_events',methods=['get','post'])
def user_view_selected_events():
    data={}
    qry="SELECT * FROM `event_child` INNER JOIN `event_master` USING(`event_master_id`)  INNER JOIN `items` USING(`item_id`) WHERE (`event_master`.`status`='pending') AND `event_master`.user_id='%s'"%(session['uid'])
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
        return redirect(url_for('user.user_home'))    
    
    if "sub_event" in request.form:
        session['date']=request.form['date']  
        session['name']=request.form['name']  
        if data['total']!=amnt:
            flash("Congragulations You Are Eligible For A discount")
        data['check']=0
    if 'pay' in request.form:    
        amnt=request.form['amt']
        qry="update event_master set `status`='paid',amount='%s',date='%s',event_name='%s' where event_master_id='%s'"%(amnt,session['date'],session['name'],session['event_master_id'])
        update(qry)
        q="INSERT INTO `payment` VALUES(NULL,'%s','%s',NOW())"%(session['event_master_id'],amnt)
        insert(q)
        flash('Payment is Successful') 
        return redirect(url_for('user.user_home')) 
    return render_template("user_view_selected_events.html",data=data)   
 
@user.route('/user_view_events',methods=['get','post'])
def user_view_order():
    data={}
    qry="SELECT * FROM `event_master`  WHERE `status`='paid' AND user_id='%s'"%(session['uid'])
    det=select(qry)
    data['all']=det  
    if "action" in request.args:
        data['check']=0
        session['id']=request.args['id']
    if "sub_replay" in request.form:
        replay=request.form['replay']
        qry="insert into `event_update` values(null,'%s','%s','pending',now())"%(session['id'],replay)
        insert(qry)
        flash("Sent Updation Successfully")  
        return redirect(url_for('user.user_view_order'))   
    return render_template("user_view_events.html",data=data)    
 
# @user.route('/user_send_compliant',methods=['get','post'])
# def user_send_compliant():
#     data={}
#     qry="SELECT * FROM `complaints` INNER JOIN `users` USING(`user_id`) where user_id='%s'"%(session['uid'])
#     det=select(qry)
#     data['all']=det
#     if "sub_comp" in request.form:
#         comp=request.form['comp']
#         qry="INSERT INTO `complaints` VALUES(NULL,'%s','%s','pending',NOW())"%(session['uid'],comp)
#         insert(qry)
#         flash("Compliant Registered")
#         return redirect(url_for('user.user_send_compliant'))    
#     return render_template("user_send_compliant.html",data=data)   

@user.route('/user_send_feedback',methods=['get','post'])
def user_send_feedback():
    if "sub_replay" in request.form:
        feedback=request.form['replay']
        qry="SELECT * FROM `feedback` WHERE `user_id`='%s'"%(session['uid'])
        det=select(qry)
        if det:
            feedback_id=det[0]['feedback_id']
            q="update feedback set feedback='%s' where feedback_id='%s'"%(feedback,feedback_id)
            update(q)
            flash("Feedback Registered")
        else:    
            qry="INSERT INTO `feedback` VALUES(NULL,'%s','%s',NOW())"%(feedback,session['uid'])
            insert(qry)
            flash("Feedback Registered")
        return redirect(url_for('user.user_send_feedback'))    
    return render_template("user_send_feedback.html")    