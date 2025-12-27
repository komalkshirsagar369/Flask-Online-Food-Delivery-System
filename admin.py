from flask import Flask, render_template, redirect, request, url_for, session, flash
from db import get_connection  # your custom DB connection function
import mysql.connector

# Direct connection for some quick queries
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Shree@369",
    database="fooddeliverydb"
)

def adminLogin():
    if request.method == "GET":
        return render_template("adminLogin.html")

    username = request.form["username"]
    password = request.form["password"]

    # Credential validations
    if not username or not password:
        flash("Username and Password are required!", "danger")
        return redirect(url_for("adminLogin"))

    if len(password) < 6:
        flash("Password must be at least 6 characters long.", "danger")
        return redirect(url_for("adminLogin"))

    # Check against database
    sql = "SELECT COUNT(*) FROM adminLogin WHERE username=%s AND password=%s"
    val = (username, password)
    cursor = con.cursor()
    cursor.execute(sql, val)
    count = int(cursor.fetchone()[0])
    cursor.close()

    if count == 0:
        flash("Invalid admin username or password. Please try again.", "danger")
        return redirect(url_for("adminLogin"))
    else:
        session["adminuser"] = username  # store admin username in session
        flash(f"Login successful! Welcome {username}.", "success")
        return redirect(url_for("adminDashboard"))

def adminDashboard():
    if "adminuser" in session:
        return render_template("adminDashboard.html")
    else:
        return redirect(url_for("adminLogin"))

def adminLogout():
    session.clear()
    return redirect(url_for("adminLogin"))

def showorders():
    return render_template("showcart.html")

def admin_users():
    cursor = con.cursor()
    cursor.execute("SELECT username, emailAddress, fullName FROM userinfo")
    users = cursor.fetchall()
    cursor.close()
    return render_template('admin_users.html', users=users)

def orders():
    cur = con.cursor()
    cur.execute("""
        SELECT oid, username, total, odate, status
        FROM orders
        ORDER BY odate DESC
    """)
    orders = cur.fetchall()
    cur.close()
    return render_template("orders.html", orders=orders)
def report_analytics():
    total_orders = 320
    total_revenue = 95800.75
    delivered_orders = 290
    cancelled_orders = 30
    active_users = 85

    return render_template('report_analytics.html',
                           total_orders=total_orders,
                           total_revenue=total_revenue,
                           delivered_orders=delivered_orders,
                           cancelled_orders=cancelled_orders,
                           active_users=active_users)
