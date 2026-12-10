import sqlite3, hashlib
con = sqlite3.connect(':memory:')
con.execute('CREATE TABLE ops (id TEXT PRIMARY KEY, digest TEXT)')
def register(key, plan):
    digest = hashlib.sha256(plan.encode()).hexdigest()
    with con:
        con.execute('INSERT OR IGNORE INTO ops VALUES (?,?)',
                    (key, digest))
        row = con.execute('SELECT digest FROM ops WHERE id=?',
                          (key,)).fetchone()
        if row[0] != digest:
            raise ValueError('idempotency conflict')
register('op-1','approved plan A')
register('op-1','approved plan A')
assert con.execute('SELECT count(*) FROM ops').fetchone()[0] == 1
