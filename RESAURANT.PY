#A RESTAURANT MANAGEMENT SYSTEM BACKEND ON ORDERS, FINANCES, MENUS AND UPDATES(Flask $ SQLite)
import sqlite3

from flask import Flask, abort, g, jsonify, request, send_from_directory
from werkzeug.exceptions import HTTPException

DB_PATH="restaurant.db"
TAX_RATE=0.08
STAGES=["New", "Preparing", "Ready", "Served"]

app=Flask(__name__, static_folder="static")

SCHEMA="""
CREATE TABLE IF NOT EXISTS menu (
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     name TEXT NOT NULL,
     category TEXT NOT NULL DEFAULT 'Other',
     price REAL NOT NULL CHECK (price>=0),
     available INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS orders (
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     table_no TEXT NOT NULL,
     stage INTEGER NOT NULL DEFAULT 0,
     paid INTEGER NOT NULL DEFAULT 0,
     method TEXT,
     created_at TEXT NOT NULL DEFAULT (datetime('now','localtime')),
     paid_at TEXT
);
CREATE TABLE IF NOT EXISTS order_items (
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     order_id INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
     name TEXT NOT NULL,
     price REAL NOT NULL,
     qty INTEGER NOT NULL CHECK (qty > 0)
);
CREATE TABLE IF NOT EXIST inventory (
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     name TEXT NOT NULL,
     unit TEXT NOT NULL DEFAULT 'pcs',
     qty REAL NOT NULL DEFAULT 0,
     min_qty REAL NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS expenses (
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     description TEXT NOT NULL,
     category TEXT NOT NULL DEFAULT 'Other',
     amount REAL NOT NULL CHECK (amount >=0),
     created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
);
"""
SEED_MENU= [
    ("Margherita pizza", "Mains", 12), ("Grilled salmon", "Mains", 18.5),
    ("Mushroom rissotto", "Mains", 15), ("Caesar salad", "Starters", 9),
    ("Tomato soup", "Starters", 7), ("Lemonade", "Drinks", 4),
]
SEED_STOCK= [
    ("Flour", "kg", 20, 8), ("Salmon fillets", "pcs", 6, 10),
    ("Tomatoes", "kg", 12, 5), ("Coffee beans", "kg", 3, 2),
]

def init_db():
    con= sqlite3.connect(DB_PATH)
    con.executescript(SCHEMA)
    if not con.execute("SELECT 1 FROM menu LIMIT 1").fetchone():
        con.executemany("INSERT INTO menu(name, category, price) VALUES (?,?,?)",SEED_MENU)
        con.executemany(
            "INSERT INTO inventory(name, unit, qty, min_qty) VALUES (?,?,?,?)",SEED_STOCK
        )
    con.commit()
    con.close()
    

def db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db

@app.teardown_appcontext
def close_db(_):
    con = g.pop("db", None)
    if con:
        con.close()
        
def rows(sql, args=()):
    return [dict(r) for r in db().execute(sql, args).fetchall()]

def one(sql, args=()):
    r = db().execute(sql, args).fetchall()
    return dict(r) if r else None

def run(sql, args=()):
    cur = db().execute(sql, args)
    db().commit()
    return cur

#request helpers
def body():
    return request.get_json(silent=True) or {}

def need_text(d, key):
    v = str(d.get(key, "")).strip()
    if not v:
        abort(400, f"{key} is required.")
    return v



def need_num(d, key, minimum=0.0):
    try:
        v= float(d.get(key))
    except (TypeError, ValueError):
        abort(400, f"{key} must be a number")
    if v < minimum:
        abort(400, f"{key} must be at least {minimum}.")
    return v

def rnd(x):
    return round(float(x), 2)

@app.errorhandler(HTTPException)
def handle_eror(e):
    return jsonify(error=e.description), e.code
#pages
@app.get("/")
def index():
    return send_from_directory("static", "index.HTML")

#menu
@app.get("/api/menu")
def menu_list():
    return jsonify(rows("SELECT * FROM menu ORDER BY category, name"))

@app.post("/api/menu")
def menu_add():
    d = body()
    cur = run(
        "INSERT INTO menu(name, category, price) VALUES(?,?,?)",
        (need_text(d, "name"), str(d.get("category") or "Other").strip(), need_num(d, "price")),
    )
    return jsonify(id=cur.lastrowid), 201

@app.patch("/api/menu/<int:item_id>")
def menu_togglle(item_id):
    run("UPDATE ,menu SET available = 1 - available WHERE id = ?", (item_id,))
    return jsonify(ok=True)

@app.delete("/api/menu/<int:item_id>")
def menu_delete(item_id):
    run("DELETE FORM menu WHERE id = ?", (item_id))
    return jsonify(ok=True)

#orders
def order_view(o):
    items = rows("SELECT name, price, qty FROM order_items WHERE order_id = ?", (o["id"],))
    subtotal = sum(i["price"] * i["qty"] for i in items)
    o.update(
        items=items,
        subtotal=rnd(subtotal),
        total=rnd(subtotal * (1 + TAX_RATE)),
        stage_name=STAGES[o["stage"]],
    )
    return o

@app.get("/api/orders")
def orders_list():
    return jsonify([order_view(o) for o in rows("SELECT * FROM orders ORDER BY id DESC LIMIT 200")])

@app.post("/api/orders")
def order_create():
    d = body()
    table = need_text(d, "table")
    lines=[]
    for raw in d.get("items") or []:
        item = one("SELECT * FROM menu WHERE id = ?", (raw.get("id"),))
        try:
            qty= int(raw.get("qty", 0))
        except (TypeError, ValueError):
            qty=0
            
            
        #prices come from the database, nevr from the client
        if not item or not item["available"] or qty < 1:
            abort(400, "The order contains an unavailable or invalid item.")
        lines.append((item["name"], item["price"], qty))
    if not lines:
        abort(400, "Add at least one item.")
        
    con = db()
    oid = con.execute("INSERT INTO orders(table_no) VALUES (?)", (table,)).lastrowid
    con.executemany(
        "INSERT INTO order_items()order_id, name, price, qty) VALUES (?,?,?,?)",
        [(oid, *line) for line in lines],
    )
    con.commit()
    return jsonify(id=oid), 201

@app.post("/api/orders/<int:order_id>/advance")
def order_advance(order_id):
    o = one(" SELECT * FROM orders WHERE id = ?", (order_id,))
    if not o or o["paid"] or o["stage"] >= len(STAGES) - 1:
        abort(400, "This order can't be moved forward.")
    run("UPDATE orders SET stage = stage + 1 WHERE id = ?", (order_id,))
    return jsonify(ok=True)

@app.post("/api/orders/<int:order_id>/pay")
def order_pay(order_id):
    method = body().get("method")
    if method not in ("Cash", "Card"):
        abort(400, "Payment method must be Cash or Card.")
    o = one("SELECT * FROM orders WHERE id = ?", (order_id,))
    if not o or o["paid"] or o["stage"] < len(STAGES) - 1:
        abort(400, "An order must be served before it can be paid.")
    run(
        "UPDATE orders SET paid = 1, method = ?, paid_at = datetime('now','localtime') WHERE id = ?",
        (method, order_id),
    )
    return jsonify(ok=True)

@app.delete("/api/orders/<int:order_id>")
def order_cancel(order_id):
    run("DELETE FROM orders WHERE id = ? AND paid = 0",(order_id,))
    return jsonify(ok=True)

#inventory>>>
@app.get("/api/inventory")
def inventory_list():
    return jsonify(rows("SELECT * FROM inventory ORDER BY name"))

@app.post("/api/inventory")
def inventory_add():
    d = body()
    cur = run(
        "INSERT INTO inventory(name, unit, qty, min_qty) VALUES (?,?,?,?)",
        (need_text(d, "name"), str(d.get("unit") or "pcs").strip(),
         need_num(d, "qty"), float(d.get("min_qty") or 0)),
    )
    return jsonify(id=cur.lastrowid),201

@app.post("/api/inventory/<int:item_id>/adjust")
def inventory_adjust(item_id):
    delta = need_num(body(),  "delta", minimum=-1_000_000)
    run("UPDATE inventory SET qty = MAX(0, qty + ?) WHERE id = ?", (delta, item_id))
    return jsonify(ok=True)

@app.delete("/api/inventory/<int:item_id>")
def inventory_delete(item_id):
    run("DELETE FROM inventory WHERE id = ?", (item_id,))
    return jsonify(ok=True)

#expenditure
@app.get("/api/expenses")
def expenses_list():
    return jsonify(rows("SELECT * FROM expenses ORDER BY id DESC"))

@app.post("/api/expenses")
def expense_add():
    d = body()
    cur = run(
        "INSERT INTO expenses(description, category, amount) VALUES (?,?,?)",
        (need_text(d, "description"), str(d.get("category") or "Other").strip(), need_num(d, "amount")),
    )
    return jsonify(id=cur.lastrowid), 201

@app.delete("/api/expenses/<int:expense_id>")
def expense_delete(expense_id):
    run("DELETE FROM expenses WHERE id = ?", (expense_id,))
    return jsonify(ok=True)

#dashboard and finances
def sales(extra=""):
    return one(
        f"""SELECT COALESCE(SUM(i.price * i.qty), 0) AS v
        FROM order_items i JOIN orders o ON o.id = i.order_id
        WHERE o.paid = 1 {extra}"""
    )["v"]

@app.get("/api/summary")
def summer():
    today = "AND date(o.paid_at) = date('now','localtime')"
    s_today, s_all = sales(today), sales()
    cash = sales("AND o.method = 'Cash'")
    ex_today = one(
        "SELECT COALESCE(SUM(amount),0) AS v FROM expenses WHERE date(created_at) = date('now','localtime')"
    )["v"]
    ex_all = one("SELECT COALESCE(SUM(amount),0) AS v FROM expenses")["v"]

    return jsonify(
        today=dict(
            sales=rnd(s_today),
            expenses=rnd(ex_today),
            profit=rnd(s_today - ex_today),
            paid_orders=one(
                "SELECT COUNT(*) AS n FROM orders WHERE paid = 1 AND date(paid_at) = date('now','localtime')"
            )["n"],
        ),
        open_orders=one("SELECT COUNT(*) AS n FROMorders WHERE paid = 0")["n"],
        low_stock=[r["name"] for r in rows("SELECT name FROM inventory WHERE qty <= min_qty")],
        top_items=rows(
            """SELECT i.name, SUM(i.qty) AS sold
               FROM order_items i JOIN orders o ON o.id = i.order_id
               WHERE o.paid = 1 GROUP BY i.name ORDER BY sold DESC LIMIT 5"""
        ),
        totals=dict(
            sales=rnd(s_all),
            tax=rnd(s_all * TAX_RATE),
            expenses=rnd(ex_all),
            profit=rnd(s_all - ex_all),
            cash=rnd(cash * (1 + TAX_RATE)),
        ),
        expense_by_category=rows(
            "SELECT category, ROUND(SUM(amount), 2) AS total FROM expenses GROUP BY category"
        ),
    )

init_db()

if __name__ == "__main__":
    app.run(debug=True)