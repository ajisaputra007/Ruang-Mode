import sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")
con = sqlite3.connect("database/database.sqlite")
cur = con.cursor()
def one(q):
    return cur.execute(q).fetchone()[0]
print("users", one("select count(*) from users"))
print("customers", one("select count(*) from users where role='customer'"))
print("categories", one("select count(*) from categories"))
print("products", one("select count(*) from products"))
print("orders", one("select count(*) from orders"))
print("items", one("select count(*) from order_items"))
print("revenue", one("select coalesce(sum(total),0) from orders where payment_status='paid'"))
for row in cur.execute("select status, count(*) from orders group by status"):
    print("status", row)
for row in cur.execute("select payment_status, count(*) from orders group by payment_status"):
    print("payment", row)
for row in cur.execute("select payment_method, count(*) from orders group by payment_method"):
    print("method", row)
print("--- categories ---")
for row in cur.execute("select c.name, count(p.id) from categories c left join products p on p.category_id=c.id group by c.id order by c.id"):
    print(row)
print("--- products ---")
for row in cur.execute("select id, name, sku, price, sale_price, stock from products order by id"):
    print(row)
print("--- orders ---")
for row in cur.execute("select id, order_number, user_id, status, payment_status, payment_method, total, created_at from orders order by id"):
    print(row)
