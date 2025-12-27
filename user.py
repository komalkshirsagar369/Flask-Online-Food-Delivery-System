import re
from flask import Flask, render_template, redirect, request, url_for, session,flash
import mysql.connector

app = Flask(__name__)
app.secret_key = "komal"  # Change this to a strong, random key

con = mysql.connector.connect(host="localhost", user="root", password="Shree@369", database="fooddeliverydb") 
cursor=con.cursor()
def homepage():
    # ---------Menu Items------------
    sql = "SELECT * FROM cat_item_vw"
    cursor = con.cursor()
    cursor.execute(sql)
    menu_items = cursor.fetchall()
    # --------Menu Categories----------
    sql = "SELECT * FROM menucategory"
    cursor = con.cursor()
    cursor.execute(sql)
    menu_categories = cursor.fetchall()
    return render_template("homepage.html", menu_items=menu_items, menu_categories=menu_categories)

def viewcategory(catid):
    sql = "SELECT * FROM cat_item_vw WHERE cid=%s"
    val = (catid,)
    cursor = con.cursor()
    cursor.execute(sql, val)
    category_items = cursor.fetchall()
    # --------Menu Categories----------
    sql = "SELECT * FROM menucategory"
    cursor = con.cursor()
    cursor.execute(sql)
    menu_categories = cursor.fetchall()
    return render_template("homepage.html", menu_items=category_items, menu_categories=menu_categories)

def ViewDetails(itemid):
    if request.method == "GET":
        sql = "select * from cat_item_vw where itemid=%s"
        val = (itemid,)
        cursor = con.cursor()
        cursor.execute(sql, val)
        item= cursor.fetchone()
        # --------Categories----------
        sql = "select * from menucategory"
        cursor = con.cursor()
        cursor.execute(sql)
        items = cursor.fetchall()
        return render_template("ViewDetails.html", item=item, items=items)
    else:
        if "username" in session:
            username = session["username"]
            qty = request.form["qty"]
            cakeid = request.form["itemid"]
            sql = "insert into mycart (itemid, username, qty) values (%s,%s,%s)"
            val = (itemid, username, qty)
            cursor = con.cursor()
            cursor.execute(sql, val)
            con.commit()
            return redirect(url_for("showcart"))
        else:
            print("not logged in")
            return redirect(url_for("login"))


def validate_username(username):
    if len(username) < 5:
        return "Username must be at least 4 characters long."
    if not re.match(r"^\w+$", username):  # letters, digits, underscores only
        return "Username can only contain letters, numbers, and underscores."
    return None

def validate_password(password):
    if len(password) < 8:
        return "Password must be at least 8 characters long."
    if not re.search(r"[A-Z]", password):
        return "Password must contain at least one uppercase letter."
    if not re.search(r"[a-z]", password):
        return "Password must contain at least one lowercase letter."
    if not re.search(r"\d", password):
        return "Password must contain at least one digit."
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return "Password must contain at least one special character."
    return None


''''def login():
    if request.method == "GET":
        return render_template("login.html")
    
    uname = request.form["uname"]
    pwd = request.form["pwd"]
    
    # Validate username first
    username_error = validate_username(uname)
    if username_error:
        return render_template("login.html", error=username_error)
    
    # Validate password
    password_error = validate_password(pwd)
    if password_error:
        return render_template("login.html", error=password_error)
    
    sql = "SELECT COUNT(*) FROM userinfo WHERE username=%s AND password=%s"
    val = (uname, pwd)
    cursor = con.cursor()
    cursor.execute(sql, val)
    count = int(cursor.fetchone()[0])
    
    if count == 0:
        return render_template("login.html", error="Invalid username or password.")
    else:
        session["username"] = uname
        return redirect(url_for("homepage"))'''
def login():
    if request.method == "GET":
        return render_template("login.html")
    else:
        uname = request.form["uname"]
        pwd = request.form["pwd"]
        cursor = con.cursor()

        # Check if username exists
        cursor.execute("SELECT password FROM userinfo WHERE username = %s", (uname,))
        result = cursor.fetchone()

        if result is None:
            error = "No such user. Please sign up first."
            return render_template("login.html", error=error)

        # Username exists, check password
        stored_password = result[0]
        if stored_password != pwd:
            error = "Invalid password. Please try again."
            return render_template("login.html", error=error)

        # Success
        session["username"] = uname
        return redirect(url_for("homepage"))

def logout():
    session.pop("username", None)
    return redirect(url_for("homepage"))
        


def signup():
    message = request.args.get("values", "")
    if request.method == "POST":
        uname = request.form["uname"]
        pwd = request.form["pwd"]
        fname = request.form["name"]
        email = request.form["email"]

        cursor = con.cursor()
        cursor.execute("SELECT COUNT(*) FROM userinfo WHERE username=%s", (uname,))
        count = int(cursor.fetchone()[0])

        if count == 0:
            sql = "INSERT INTO userinfo (username, password, fullName, emailAddress) VALUES (%s, %s, %s, %s)"
            val = (uname, pwd, fname, email)
            cursor.execute(sql, val)
            con.commit()

            # Show success message on signup page
            return render_template("signup.html", message="Signup successful! Redirecting to login...", redirect=True)
        else:
            return render_template("signup.html", message="User already present.")

    return render_template("signup.html", message=message)

def showcart():
    # Ensure "username" is checked, consistent with login()
    if "username" in session: 
        cursor = con.cursor() # Create a new cursor for the request
        if request.method == "GET":
            sql = "select * from cart_vw where username=%s"
            val = (session["username"],) # Use "username" here
            cursor.execute(sql, val)
            records = cursor.fetchall()

            # 'subtotal' is confirmed from your `cart_vw` output.
            sql = "select sum(subtotal) from cart_vw where username=%s" 
            val = (session["username"],)
            cursor.execute(sql, val)
            # Handle case where sum might be NULL if cart is empty for the user
            total = cursor.fetchone()[0] or 0 
            session["total"] = total
            cursor.close() # Close the cursor
            return render_template("showcart.html", records=records)
        else: # request.method == "POST"
            action = request.form["action"]
            cart_id = request.form["cart_id"]
            
            if action == "delete":                
                sql = "delete from mycart where itemid = %s"
                val = (cart_id,)
                cursor.execute(sql, val)
                con.commit()
                flash("Item removed from cart.", "success")
            else: # This handles action == "edit"
                qty = request.form.get("qty") # Use .get() for safety
                sql = "update mycart set qty=%s where itemid=%s"
                val = (qty, cart_id)                
                cursor.execute(sql, val)
                con.commit()
                flash(f"Quantity updated to {qty}.", "success") # F-string for dynamic message
            
            cursor.close() # Close the cursor
            return redirect(url_for("showcart"))   

def makepayment():
    if request.method == "GET":
        return render_template("makepayment.html")
    else:
        card_no = request.form["card_no"]
        cvv = request.form["cvv"]
        expiry = request.form["expiry"]

        sql = "SELECT COUNT(*) FROM payment WHERE cardno = %s AND cvv = %s AND expiry = %s"
        val = (card_no, cvv, expiry)
        cursor = con.cursor()
        cursor.execute(sql, val)
        count = int(cursor.fetchone()[0])

        if count == 1:
            # Card details are valid
            amount = session["total"]

            sql1 = "UPDATE payment SET amount = amount - %s WHERE cardno = %s"  # Buyer
            sql2 = "UPDATE payment SET amount = amount + %s WHERE cardno = 222"  # Owner
            val1 = (amount, card_no)
            val2 = (amount,)
            cursor.execute(sql1, val1)
            cursor.execute(sql2, val2)
            con.commit()

            flash("Payment successful! Thank you for your order.", "success")
            return redirect(url_for("makepayment"))  # You could redirect to homepage if preferred
        else:
            flash("Invalid card details. Please try again.")
            return redirect(url_for("makepayment"))
def about():
    return render_template("about.html")