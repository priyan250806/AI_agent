"""Login for the database page. Passwords are stored only as salted PBKDF2 hashes."""
import hashlib, hmac, os, time
import db

TABLE = """CREATE TABLE IF NOT EXISTS users(user_id TEXT PRIMARY KEY, salt BLOB, hash BLOB,
           fails INTEGER DEFAULT 0, locked_until REAL DEFAULT 0)"""
ROUNDS, MAX_FAILS, LOCK_SECONDS = 600_000, 3, 300


def digest(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ROUNDS)


def create_user(user_id, password):
    """Adds a user, or changes the password of an existing one."""
    if not user_id.strip() or len(password) < 8:
        raise ValueError("Enter a user ID and a password of at least 8 characters.")
    salt = os.urandom(16)
    with db.connect() as c:
        c.execute(TABLE)
        c.execute("INSERT OR REPLACE INTO users(user_id, salt, hash) VALUES(?,?,?)",
                  (user_id.strip(), salt, digest(password, salt)))


def has_users():
    with db.connect() as c:
        c.execute(TABLE)
        return c.execute("SELECT COUNT(*) FROM users").fetchone()[0] > 0


def verify(user_id, password):
    """Returns (ok, message). Locks the user for 5 minutes after 3 wrong passwords."""
    wrong = "Wrong user ID or password."
    with db.connect() as c:
        c.execute(TABLE)
        c.execute("BEGIN IMMEDIATE")
        row = c.execute("SELECT salt, hash, fails, locked_until FROM users WHERE user_id=?",
                        (user_id.strip(),)).fetchone()
        if not row:
            digest(password, b"0" * 16)          # same delay, so unknown IDs are not revealed
            return False, wrong
        salt, stored, fails, locked = row
        if time.time() < locked:
            return False, f"Too many attempts. Try again in {int(locked - time.time()) + 1} seconds."
        ok = hmac.compare_digest(digest(password, salt), stored)
        fails = 0 if ok else fails + 1
        locked = time.time() + LOCK_SECONDS if fails >= MAX_FAILS else 0
        c.execute("UPDATE users SET fails=?, locked_until=? WHERE user_id=?",
                  (0 if locked else fails, locked, user_id.strip()))
    return ok, "" if ok else wrong
