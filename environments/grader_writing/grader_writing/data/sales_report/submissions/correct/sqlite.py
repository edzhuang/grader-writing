import csv, json, sqlite3, sys
db = sqlite3.connect(":memory:"); db.execute("create table t (region text, units int, price int, status text)")
with open(sys.argv[1], newline="") as f:
    db.executemany("insert into t values (:region, :units, :price, :status)", csv.DictReader(f))
q = "select region, count(*), sum(units), sum(units * price) from t where status = 'paid' group by region"
json.dump({r: dict(orders=n, units=u, cents=c) for r, n, u, c in db.execute(q)}, open(sys.argv[2], "w"))
