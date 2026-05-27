from flask import Flask, render_template, redirect
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

# DATABASE CONNECTION

def get_db_connection():

    conn = sqlite3.connect('coffee.db')

    conn.row_factory = sqlite3.Row

    return conn

# CREATE DATABASE TABLE

def create_table():

    conn = get_db_connection()

    conn.execute('''

        CREATE TABLE IF NOT EXISTS coffees (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            votes INTEGER DEFAULT 0

        )

    ''')

    conn.commit()

    coffees = conn.execute(

        'SELECT * FROM coffees'

    ).fetchall()

    # INSERT DEFAULT COFFEES

    if len(coffees) == 0:

        coffee_list = [

            ('Espresso', 15),
            ('Cappuccino', 12),
            ('Latte', 10),
            ('Mocha', 9),
            ('Americano', 8),
            ('Macchiato', 14),
            ('Flat White', 11),
            ('Irish Coffee', 5),
            ('Cold Coffee', 7),
            ('Affogato', 6),
            ('Turkish Coffee', 13),
            ('Cafe au Lait', 4),
            ('Vienna Coffee', 8),
            ('Iced Latte', 9),
            ('Black Coffee', 10),
            ('Doppio', 7),
            ('Ristretto', 5),
            ('Frappe', 12),
            ('Bulletproof Coffee', 6),
            ('Cortado', 9),
            ('Nitro Cold Brew', 13),
            ('Caramel Latte', 11),
            ('Hazelnut Coffee', 8),
            ('Vanilla Latte', 10),
            ('Chocolate Mocha', 14)

        ]

        conn.executemany(

            '''

            INSERT INTO coffees
            (name, votes)

            VALUES (?, ?)

            ''',

            coffee_list

        )

        conn.commit()

    conn.close()

create_table()

# HOME PAGE

@app.route('/')
def home():

    conn = get_db_connection()

    coffees = conn.execute(

        '''

        SELECT * FROM coffees
        ORDER BY votes DESC

        '''

    ).fetchall()

    conn.close()

    return render_template(

        'index.html',

        coffees=coffees

    )

# VOTE ROUTE

@app.route('/vote/<int:id>')
def vote(id):

    conn = get_db_connection()

    conn.execute(

        '''

        UPDATE coffees

        SET votes = votes + 1

        WHERE id = ?

        ''',

        (id,)

    )

    conn.commit()

    conn.close()

    return redirect('/')

if __name__ == '__main__':

    app.run(debug=True)