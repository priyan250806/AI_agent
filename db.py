"""SQLite storage (built into Python). The file safeagent.db appears next to this one."""
import contextlib, json, os, sqlite3, time

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "safeagent.db")
SCHEMA = """
CREATE TABLE IF NOT EXISTS emails(id INTEGER PRIMARY KEY, log TEXT, time TEXT, message_id TEXT,
  sender TEXT, subject TEXT, body TEXT, request TEXT, risk TEXT, status TEXT);
CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY, log TEXT, entry TEXT);
CREATE TABLE IF NOT EXISTS sent(id INTEGER PRIMARY KEY, log TEXT, time TEXT, recipient TEXT,
  subject TEXT, body TEXT, real INTEGER);
CREATE TABLE IF NOT EXISTS refunds(log TEXT, order_id TEXT, amount REAL, time TEXT, PRIMARY KEY(log, order_id));
CREATE TABLE IF NOT EXISTS orders(order_id TEXT PRIMARY KEY, paid REAL, customer TEXT);
INSERT OR IGNORE INTO orders VALUES('1001', 1200, 'ravi@customer.com'), ('1002', 450, 'arun@customer.com');
"""


@contextlib.contextmanager
def connect():
    con = sqlite3.connect(PATH, timeout=10)
    try:
        con.executescript(SCHEMA)
        with con:                 # commits, or rolls back on error
            yield con
    finally:
        con.close()


def now():
    return time.strftime("%Y-%m-%d %H:%M:%S")


def add_email(log, doc, request, status):
    with connect() as c:
        return c.execute("INSERT INTO emails(log,time,message_id,sender,subject,body,request,status) "
                         "VALUES(?,?,?,?,?,?,?,?)",
                         (log, now(), doc.get("id", ""), doc["from"], doc.get("subject", ""),
                          doc["body"], request, status)).lastrowid


def set_email(row, status, risk=None):
    with connect() as c:
        c.execute("UPDATE emails SET status=?, risk=COALESCE(?, risk) WHERE id=?", (status, risk, row))


def add_sent(log, to, subject, body, real):
    with connect() as c:
        c.execute("INSERT INTO sent(log,time,recipient,subject,body,real) VALUES(?,?,?,?,?,?)",
                  (log, now(), to, subject, body, int(real)))


def add_refund(log, order_id, amount):
    with connect() as c:
        c.execute("INSERT OR IGNORE INTO refunds VALUES(?,?,?,?)", (log, order_id, amount, now()))


def refunds(log):
    with connect() as c:
        return dict(c.execute("SELECT order_id, amount FROM refunds WHERE log=?", (log,)))


def orders():
    """(amount paid, customer address) for each order."""
    with connect() as c:
        rows = c.execute("SELECT order_id, paid, customer FROM orders").fetchall()
    return {o: p for o, p, _ in rows}, {o: who for o, _, who in rows}


def rows(table, log):
    assert table in ("emails", "sent", "refunds")
    with connect() as c:
        c.row_factory = sqlite3.Row
        return [dict(r) for r in c.execute(f"SELECT * FROM {table} WHERE log=?", (log,))]
