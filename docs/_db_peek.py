import sqlite3
import sys

sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("database/database.sqlite")
c.row_factory = sqlite3.Row
print("CATEGORIES")
for r in c.execute("select id,name,slug,is_active from categories"):
    print(dict(r))
print("PRODUCTS")
for r in c.execute("select id,category_id,name,sku,price,sale_price,stock,size,color,material,is_active,is_featured from products order by id"):
    print(dict(r))
print("COUNTS")
for t in ["users", "categories", "products", "orders", "order_items"]:
    print(t, c.execute("select count(*) from " + t).fetchone()[0])
print("REVENUE", c.execute("select sum(total) from orders where payment_status='paid'").fetchone()[0])
