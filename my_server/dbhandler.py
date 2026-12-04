import sqlite3
from my_server import app


def create_connection(db_file = app.config['DB_PATH']):
    conn = None
    try:
        conn = sqlite3.connect(db_file)
    except sqlite3.Error as e:
        print(e)
    return conn

def get_querey(sql, bindings):
    conn = create_connection()
    cur = conn.cursor()
    if (len(bindings) > 0):
        res = cur.execute(sql, bindings).fetchall()
    else:
        res = cur.execute(sql).fetchall()
    conn.commit()
    conn.close()
    return res

def sort_querey(sql, bindings):
    conn = create_connection()
    cur = conn.cursor()
    if (len(bindings) > 0):
        res = cur.executemany(sql, bindings).fetchall()
    else:
        res = cur.executemany(sql).fetchall()
    conn.commit()
    conn.close()
    return res

def get_querey_one(sql):
    conn = create_connection()
    cur = conn.cursor()
    res = cur.execute(sql).fetchone()
    conn.commit()
    conn.close()
    return res

def get_querey_no_params(sql):
    conn = create_connection()
    cur = conn.cursor()
    res = cur.execute(sql).fetchmany()
    print(res, "res i get_querey_no_params", sql, "fråga")
    conn.commit()
    conn.close()
    return res

def set_querey(sql, bindings):
    conn = create_connection()
    cur = conn.cursor()
    print(sql,bindings)
    res = cur.execute(sql, bindings)
    conn.commit()
    conn.close()
    return res