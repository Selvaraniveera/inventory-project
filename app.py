from flask import Flask, render_template, request, redirect, session
import sqlite3


app = Flask(__name__, template_folder="templates", static_folder="static")

app.secret_key = "inventory_secret"


DB_NAME = "inventory.db"



def db():

    con = sqlite3.connect(DB_NAME)

    con.row_factory = sqlite3.Row

    return con





# ================= DATABASE =================


con = db()

cur = con.cursor()



cur.execute("""
CREATE TABLE IF NOT EXISTS users(

id INTEGER PRIMARY KEY,
username TEXT,
password TEXT

)
""")


cur.execute("""
CREATE TABLE IF NOT EXISTS products(

id INTEGER PRIMARY KEY AUTOINCREMENT,
productid TEXT,
name TEXT,
quantity INTEGER,
price REAL,
category TEXT

)
""")


# Create login user

user = cur.execute(
"SELECT * FROM users WHERE username='rani'"
).fetchone()


if not user:

  cur.execute("""
INSERT OR REPLACE INTO users
(id,username,password)

VALUES(1,'rani','9976')
""")



con.commit()

con.close()







# ================= LOGIN =================


@app.route("/")
def login():

    return render_template("login.html")





@app.route("/login", methods=["POST"])
def login_check():


    username = request.form["username"]

    password = request.form["password"]



    con = db()


    user = con.execute(
    """
    SELECT * FROM users
    WHERE username=? AND password=?
    """,
    (username,password)

    ).fetchone()



    con.close()



    if user:

        session["user"] = username

        return redirect("/dashboard")



    return "Invalid Username or Password"








# ================= DASHBOARD =================


@app.route("/dashboard")
def dashboard():


    if "user" not in session:

        return redirect("/")



    con = db()



    total = con.execute(
    "SELECT COUNT(*) FROM products"
    ).fetchone()[0]



    stock = con.execute(
    "SELECT SUM(quantity) FROM products"
    ).fetchone()[0]



    value = con.execute(
    "SELECT SUM(quantity*price) FROM products"
    ).fetchone()[0]



    con.close()



    return render_template(
    "dashboard.html",
    total=total,
    stock=stock or 0,
    value=value or 0
    )








# ================= ADD PRODUCT =================


@app.route("/add", methods=["GET","POST"])
def add():


    if "user" not in session:

        return redirect("/")



    if request.method=="POST":


        data=request.form



        con=db()



        con.execute("""
        INSERT INTO products
        (productid,name,quantity,price,category)

        VALUES(?,?,?,?,?)

        """,

        (
        data["productid"],
        data["name"],
        data["quantity"],
        data["price"],
        data["category"]
        ))



        con.commit()

        con.close()



        return redirect("/products")



    return render_template("add_product.html")










# ================= PRODUCTS =================


@app.route("/products")
def products():


    if "user" not in session:

        return redirect("/")



    con=db()



    products = con.execute(
    "SELECT * FROM products"
    ).fetchall()



    con.close()



    return render_template(
    "products.html",
    products=products
    )









# ================= DELETE =================


@app.route("/delete/<int:id>")
def delete(id):


    con=db()



    con.execute(
    "DELETE FROM products WHERE id=?",
    (id,)
    )


    con.commit()

    con.close()



    return redirect("/products")









# ================= EDIT =================


@app.route("/edit/<int:id>", methods=["GET","POST"])
def edit(id):


    con=db()



    if request.method=="POST":


        data=request.form



        con.execute("""
        UPDATE products SET

        productid=?,
        name=?,
        quantity=?,
        price=?,
        category=?

        WHERE id=?

        """,

        (

        data["productid"],
        data["name"],
        data["quantity"],
        data["price"],
        data["category"],
        id

        ))



        con.commit()

        con.close()



        return redirect("/products")





    product = con.execute(
    "SELECT * FROM products WHERE id=?",
    (id,)
    ).fetchone()



    con.close()



    return render_template(
    "edit_product.html",
    product=product
    )










# ================= LOGOUT =================


@app.route("/logout")
def logout():


    session.clear()


    return redirect("/")







if __name__=="__main__":

    app.run(debug=True)