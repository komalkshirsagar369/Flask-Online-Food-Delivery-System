from flask import render_template, redirect, request, url_for
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root", password="Shree@369", database="fooddeliverydb")
cursor = con.cursor()

def addMenuCategory():
    if request.method == "GET":
        return render_template("addMenuCategory.html")
    else:
        cat_name = request.form["cat_name"]
        sql = "insert into MenuCategory (cname) values (%s)"
        val = (cat_name,)
        cursor.execute(sql, val)
        con.commit()
        return redirect(url_for("showAllMenuCategory"))

def showAllMenuCategory():
    sql = "select * from MenuCategory"
    cursor.execute(sql)
    menu_cats = cursor.fetchall()
    return render_template("showAllMenuCategory.html", menu_cats=menu_cats)

def editMenuCategory(cid):
    if request.method == "GET":
        sql = "select * from MenuCategory where cid=%s"
        val = (cid,)
        cursor.execute(sql, val)
        menu_cat = cursor.fetchone()
        if menu_cat:
            return render_template("editMenuCategory.html", menu_cat=menu_cat)
        else:
            return "Category not found."
    else:
        cname = request.form["cat_name"]
        sql = "UPDATE MenuCategory SET cname=%s WHERE cid=%s"
        val = (cname, cid)
        cursor.execute(sql, val)
        con.commit()
        return redirect(url_for("showAllMenuCategory"))

def deleteMenuCategory(cid):
    if request.method == "GET":
        return render_template("deleteConfirmation.html", item_type="Menu Category", delete_url=url_for("deleteMenuCategory", cid=cid))
    else:
        action = request.form["action"]
        if action == "Yes":
            sql = "delete from MenuCategory where cid=%s"
            val = (cid,)
            cursor=con.cursor()
            cursor.execute(sql, val)
            con.commit()
        return redirect(url_for("showAllMenuCategory"))
