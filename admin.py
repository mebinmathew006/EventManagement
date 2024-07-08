
from flask import Blueprint,render_template,request,redirect,url_for,flash,session
from database import * 
admin=Blueprint('admin',__name__)
import uuid

@admin.route("/admin_home",methods=['get','post'])
def admin_home():
    return render_template("admin_home.html")
    
@admin.route('/admin_man_category',methods=['get','post'])
def admin_man_category():
    data={}
    qry="SELECT * FROM categories"
    det=select(qry)
    data['all']=det
    if 'action' in request.args:
        action=request.args['action']
        category_id=request.args['category_id']
    else:
        action=None
    if action=="update":
        qry="select * from categories where category_id='%s'"%(category_id)
        det=select(qry) 
        data['up']=det
        
    if 'category_upd' in request.form:
        category=request.form['category']
        
        qry="update categories set category_name='%s' where category_id='%s'"%(category,category_id)
        update(qry)
        flash('Updated Successfully')
        return redirect(url_for('admin.admin_man_category'))
        
    if action=="delete":
       qry="delete from categories where category_id='%s'"%(category_id) 
       flash('Deleted Successfully')
       delete(qry)  
       return redirect(url_for('admin.admin_man_category'))
    if 'category_add' in request.form:
        categor=request.form['category1']
        qry="insert into categories values (null,'%s')"%(categor)
        insert(qry)
        flash('Added Successfully')
        return redirect(url_for('admin.admin_man_category'))
    return render_template("admin_man_category.html",data=data) 


@admin.route('/admin_man_offer',methods=['get','post'])
def admin_man_offer():
    data={}
    qry="SELECT * FROM `offer`"
    det=select(qry)
    data['all']=det
    if 'action' in request.args:
        action=request.args['action']
        offer_id=request.args['offer_id']
    else:
        action=None
    if action=="update":
        qry="select * from offer where offer_id='%s'"%(offer_id)
        det=select(qry) 
        data['up']=det
        
    if 'offer_upd' in request.form:
        offer_amount=request.form['offer']
        discount=request.form['discount']
        qry="update offer set offer_amount='%s',offer_discount_amount='%s' where offer_id='%s'"%(offer_amount,discount,offer_id)
        update(qry)
        flash('Updated Successfully')
        return redirect(url_for('admin.admin_man_offer'))
        
    if action=="delete":
       qry="delete from offer where offer_id='%s'"%(offer_id) 
       flash('Deleted Successfully')
       delete(qry)  
       return redirect(url_for('admin.admin_man_offer'))
    if 'offer_add' in request.form:
        offer=request.form['offer']
        discount=request.form['discount']
        qry="insert into offer values (null,'%s','%s')"%(offer,discount)
        insert(qry)
        flash('Added Successfully')
        return redirect(url_for('admin.admin_man_offer'))
    return render_template("admin_add_offer.html",data=data) 



@admin.route('/admin_man_items',methods=['get','post'])
def admin_man_items():
    data={}
    qry="SELECT * FROM categories"
    det=select(qry)
    data['cate']=det
    qry="SELECT * FROM items  inner join categories using(category_id)"
    det=select(qry)
    data['all']=det
    if 'action' in request.args:
        action=request.args['action']
        item_id=request.args['item_id']
    else:
        action=None
    if action=="update":
        qry="select * from items  inner join categories using(category_id) where item_id='%s'"%(item_id)
        det=select(qry) 
        if det:
            data['up']=det
            session['path']=det[0]['image']
        
    if 'category_upd' in request.form:
        item=request.form['item_name']
        amount=request.form['amount']
        details=request.form['details']
        category_id=request.form['category_id']
        image=request.files['image']
        if image:
            path='static/'+str(uuid.uuid4())+image.filename
            image.save(path)
        else:
            path=session['path']
       
        qry="update items set category_id='%s',item_name='%s',amount='%s',details='%s',image='%s' where item_id='%s'"%(category_id,item,amount,details,path,item_id)
        update(qry)
        flash('Updated Successfully')
        return redirect(url_for('admin.admin_man_items'))
        
    if action=="delete":
       qry="delete from items where item_id='%s'"%(item_id) 
       flash('Deleted Successfully')
       delete(qry)  
       return redirect(url_for('admin.admin_man_category'))
    if 'category_add' in request.form:
        item=request.form['item_name']
        amount=request.form['amount']
        details=request.form['details']
        category_id=request.form['category_id']
        image=request.files['image']
        path='static/'+str(uuid.uuid4())+image.filename
        image.save(path)
        qry="insert into items values (null,'%s','%s','%s','%s','%s')"%(category_id,item,amount,details,path)
        insert(qry)
        flash('Added Successfully')
        return redirect(url_for('admin.admin_man_items'))
    return render_template("admin_add_items.html",data=data)    


@admin.route('/admin_view_events',methods=['get','post'])
def admin_view_events():
    data={}
    qry="SELECT * FROM `event_master` INNER JOIN `user` USING(`user_id`) WHERE `event_master`.`status`!='rejected' and `event_master`.`status`='paid'  "
    det=select(qry)
    data['all']=det
    if 'action' in request.args:
        action=request.args['action']
        event_master_id=request.args['event_master_id']
    else:
        action=None
    if action=="accept":
        qry="UPDATE `event_master` SET `status`='accepted' WHERE `event_master_id`='%s'"%(event_master_id)
        update(qry)
        flash('Accepted Successfully')
        return redirect(url_for('admin.admin_view_events'))
    if action=="view":
        
        qry="SELECT * FROM `event_child` INNER JOIN `items` USING(`item_id`) INNER JOIN `event_master` USING(`event_master_id`)  WHERE `event_master_id`='%s'"%(event_master_id)
        data['view']=select(qry)

    if action=="payment":
        
        qry="select * from payment where event_master_id='%s'"%(event_master_id )  
        det=select(qry) 
        data['pay']=det 
    if action=="updation":
        qry="SELECT * FROM `event_update` WHERE `event_master_id`='%s'"%(event_master_id )  
        det=select(qry) 
        if det:
            data['upda']=det 
        else:
            flash("There is no updation from user")    
            return redirect(url_for('admin.admin_view_events'))
    if action=="reject":
      qry="UPDATE `event_master` SET `status`='rejected' WHERE `event_master_id`='%s'"%(event_master_id)
      update(qry)
      flash('Rejected Successfully')
      return redirect(url_for('admin.admin_view_events'))

    if action=="replay":
      session['comp_id']=request.args['event_master_id']

      data['replay']=0
      
    if "sub_replay" in request.form:

        replay=request.form['replay']
        qry="UPDATE `event_update` SET `reply`='%s' WHERE `event_update_id`='%s'"%(replay,session['comp_id'])
        update(qry)
        flash("Replied")
        return redirect(url_for('admin.admin_view_events'))  


    return render_template("admin_view_booking.html",data=data)  

@admin.route('/admin_view_product',methods=['get','post'])
def admin_view_product():
    data={}
    qry="SELECT * FROM `products` INNER JOIN `product_category` USING(`category_id`) INNER JOIN `shops` USING(`shop_id`) "
    det=select(qry)
    data['all']=det
    return render_template("admin_view_products.html",data=data) 

@admin.route('/admin_view_feedback',methods=['get','post'])
def admin_view_stock():
    data={}
    qry="SELECT * FROM `feedback` INNER JOIN USER USING(user_id) ORDER BY `feedback_id` DESC"
    det=select(qry)
    data['all']=det
    return render_template("admin_view_feedback.html",data=data)    
  
@admin.route('/admin_view_users',methods=['get','post'])
def admin_view_users ():
    data={}
    qry="SELECT * FROM user"
    det=select(qry)
    data['all']=det 
       
    return render_template("admin_view_users.html",data=data) 
 