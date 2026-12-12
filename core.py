# Created and owned by Shoukhin.
import json,re
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}",x):raise ValueError("invalid identifier")
    return x
def number(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid number")
    return x
def items(x,limit=10000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import sqlite3
def text(x):
    if not isinstance(x,str) or len(x)>200 or any(ord(c)<32 for c in x):raise ValueError("invalid text")
    return x
class Inventory:
    def __init__(self,db):
        self.conn=sqlite3.connect(db,timeout=5)
        self.conn.row_factory=sqlite3.Row
        self.conn.execute("CREATE TABLE IF NOT EXISTS devices(id TEXT PRIMARY KEY, first_seen INTEGER NOT NULL, last_seen INTEGER NOT NULL, label TEXT NOT NULL DEFAULT '', vendor TEXT NOT NULL DEFAULT '', role TEXT NOT NULL DEFAULT '')")
        self.conn.commit()
    def close(self):self.conn.close()
    def apply(self,operations):
        results=[]
        with self.conn:
            for x in items(operations,1000):
                action=x["action"]
                if action=="observe":
                    i=ident(x["id"]);t=number(x["at"])
                    self.conn.execute("INSERT INTO devices(id,first_seen,last_seen) VALUES(?,?,?) ON CONFLICT(id) DO UPDATE SET first_seen=min(first_seen,excluded.first_seen),last_seen=max(last_seen,excluded.last_seen)",(i,t,t))
                elif action=="edit":
                    i=ident(x["id"]);values=[text(x[k]) for k in ("label","vendor","role")]
                    if self.conn.execute("UPDATE devices SET label=?,vendor=?,role=? WHERE id=?",(*values,i)).rowcount!=1:raise ValueError("unknown device")
                elif action=="list":
                    found=self.conn.execute("SELECT * FROM devices ORDER BY id LIMIT 10001").fetchall()
                    if len(found)>10000:raise ValueError("inventory limit")
                    results.append([dict(r) for r in found])
                else:raise ValueError("unknown action")
        return {"lists":results}
def run(d,db=":memory:"):
    store=Inventory(db)
    try:return store.apply(d["operations"])
    finally:store.close()
