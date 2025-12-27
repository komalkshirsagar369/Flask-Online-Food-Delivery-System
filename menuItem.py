from flask import render_template, redirect, request, url_for
import mysql.connector
from werkzeug.utils import secure_filename

con = mysql.connector.connect(host="localhost", user="root", password="Shree@369", database="fooddeliverydb")
cursor = con.cursor()
def addMenuItem():
    if request.method == "GET":
        sql = "select * from menucategory"
        cursor = con.cursor()
        cursor.execute(sql)
        cats = cursor.fetchall()
        return render_template("addMenuItem.html", cats=cats)
    else:
        item_name = request.form["item_name"]
        description = request.form["description"]
        price = request.form["price"]
        cid = request.form["cid"]
        f = request.files['image_url']
        filename = secure_filename(f.filename)
        filename = "static/Images/" + f.filename
        # This will save the file to the specified location
        f.save(filename)
        filename = "Images/" + f.filename
        cursor = con.cursor()
        sql = '''insert into menuitem
        (item_name,description,price,image_url,cid) values
        (%s,%s,%s,%s,%s)'''
        val = (item_name, description, price, filename, cid)
        cursor.execute(sql, val)
        con.commit()
        return redirect(url_for("showAllMenuItems"))

def showAllMenuItems():
    sql = "SELECT mi.itemid, mi.item_name, mi.description, mi.price, mi.image_url, mc.cname " \
          "FROM MenuItem AS mi JOIN MenuCategory AS mc ON mi.cid = mc.cid"
    cursor.execute(sql)
    menu_items = cursor.fetchall()
    return render_template("showAllMenuItems.html", menu_items=menu_items)

def editMenuItem(itemid):
    if request.method == "GET":
        sql = "SELECT * FROM MenuItem WHERE itemid=%s"
        val = (itemid,)
        cursor.execute(sql, val)
        menu_item = cursor.fetchone()
        if menu_item:
            # Fetch categories for the dropdown
            cursor.execute("SELECT cid, cname FROM MenuCategory")
            menu_categories = cursor.fetchall()
            return render_template("editMenuItem.html", menu_item=menu_item, menu_categories=menu_categories)
        else:
            return "Menu Item not found."
    else:
        item_name = request.form["item_name"]
        description = request.form["description"]
        price = request.form["price"]
        #image_url = request.form["image_url"]
        cid = request.form["cid"]

        sql = "UPDATE MenuItem SET item_name=%s, description=%s, price=%s, cid=%s WHERE itemid=%s"
        val = (item_name, description, price, cid, itemid)
        cursor.execute(sql, val)
        con.commit()
        return redirect(url_for("showAllMenuItems"))
'''def editMenuItem(item_id):
    if request.method == "GET":
        sql = "select * from menuitem where item_id=%s"
        val = (item_id,)
        cusor = con.cursor()
        cusor.execute(sql, val)
        menu_item = cusor.fetchone()
        return render_template("editMenuItem.html", menu_item=menu_item)
    else:
        sql = "update menuitem set item_name=%s, description=%s, price=%s, cid=%s WHERE item_id=%s"
        item_name = request.form["item_name"]
        description = request.form["description"]
        price = request.form["price"]
        cid = request.form["cid"]
        val = (item_name, description, price, cid, item_id)
        cursor = con.cursor()
        cursor.execute(sql, val)
        con.commit()
        return redirect(url_for("showAllMenuItems"))'''

def deleteMenuItem(itemid):
    cursor = con.cursor()
    sql = "SELECT item_name FROM MenuItem WHERE itemid=%s"
    val = (itemid,)
    cursor.execute(sql, val)
    menu_item = cursor.fetchone()
    if request.method == "GET":
        if menu_item:
            return render_template("deleteMenuItem.html", item_name=menu_item[0], itemid=itemid)
        else:
            return "Menu item not found."

    else:
        action = request.form["action"]
        if action == "Yes":
            sql_delete = "DELETE FROM MenuItem WHERE item_id=%s"
            val_delete = (itemid,)
            cursor.execute(sql_delete, val_delete)
            con.commit()
        return redirect(url_for("showAllMenuItems"))
   