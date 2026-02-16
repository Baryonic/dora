from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Change this for production
DATABASE = 'reservations.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    if not os.path.exists(DATABASE):
        conn = get_db_connection()
        with open('schema.sql') as f:
            conn.executescript(f.read())
        conn.close()
        print("Initialized the database.")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/gallery')
def gallery():
    # Placeholder list of images - in a real app, this could come from a folder scan or DB
    images = [f'room_{i}.jpg' for i in range(1, 7)] 
    return render_template('gallery.html', images=images)

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/booking', methods=('GET', 'POST'))
def booking():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        check_in = request.form['check_in']
        check_out = request.form['check_out']
        guests = request.form['guests']
        
        if not name or not email or not check_in or not check_out:
            flash('Please fill out all required fields!')
        else:
            conn = get_db_connection()
            conn.execute('INSERT INTO reservations (name, email, phone, check_in, check_out, guests) VALUES (?, ?, ?, ?, ?, ?)',
                         (name, email, phone, check_in, check_out, guests))
            conn.commit()
            conn.close()
            flash('Reservation request submitted successfully!')
            return redirect(url_for('index'))
            
    return render_template('booking.html')

@app.route('/reservations')
def reservations():
    # Simple admin view to see reservations (In production, protect this route!)
    conn = get_db_connection()
    reservations = conn.execute('SELECT * FROM reservations').fetchall()
    conn.close()
    return render_template('reservations_list.html', reservations=reservations)

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
