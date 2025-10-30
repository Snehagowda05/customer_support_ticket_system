from flask import Flask, render_template, request, redirect, url_for, flash
from ticket import Ticket
import database as db

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Initialize DB
db.init_db()

# Home page
@app.route('/')
def home():
    tickets = db.get_all_tickets()
    return render_template('index.html', tickets=tickets)

# Create ticket
@app.route('/create', methods=['GET', 'POST'])
def create_ticket():
    if request.method == 'POST':
        name = request.form['name']
        issue = request.form['issue']
        priority = request.form['priority']
        due_date = request.form['due_date']
        ticket = Ticket(name, issue, priority, due_date)
        db.add_ticket(ticket)
        flash("✅ Ticket created successfully!")
        return redirect(url_for('home'))
    return render_template('create_ticket.html')

# Update ticket
@app.route('/update/<int:ticket_id>', methods=['POST'])
def update_ticket(ticket_id):
    status = request.form.get('status')
    assigned = request.form.get('assigned')
    db.update_ticket(ticket_id, status, assigned)
    flash(f"✅ Ticket {ticket_id} updated successfully!")
    return redirect(url_for('home'))

# Delete ticket
@app.route('/delete/<int:ticket_id>', methods=['POST'])
def delete_ticket(ticket_id):
    db.delete_ticket(ticket_id)
    flash(f"✅ Ticket {ticket_id} deleted successfully!")
    return redirect(url_for('home'))

# Export tickets
@app.route('/export', methods=['POST'])
def export_tickets():
    db.export_tickets_to_csv()
    flash("✅ Tickets exported to tickets.csv!")
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)



    
