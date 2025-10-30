import sqlite3
from ticket import Ticket
import csv

DB_NAME = "tickets.db"

# Initialize database
def init_db():
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            issue TEXT NOT NULL,
            status TEXT NOT NULL,
            assigned TEXT NOT NULL,
            priority TEXT NOT NULL,
            due_date TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Add a new ticket
def add_ticket(ticket):
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO tickets (name, issue, status, assigned, priority, due_date)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (ticket.name, ticket.issue, ticket.status, ticket.assigned, ticket.priority, ticket.due_date))
    conn.commit()
    conn.close()

# Get all tickets
def get_all_tickets():
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tickets")
    rows = cursor.fetchall()
    conn.close()

    tickets = []
    for row in rows:
        ticket = Ticket(row[1], row[2], row[5], row[6])
        ticket.id = row[0]
        ticket.status = row[3]
        ticket.assigned = row[4]
        tickets.append(ticket)
    return tickets

# Update ticket
def update_ticket(ticket_id, status, assigned):
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute("UPDATE tickets SET status=?, assigned=? WHERE id=?", (status, assigned, ticket_id))
    conn.commit()
    conn.close()

# Delete ticket
def delete_ticket(ticket_id):
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tickets WHERE id=?", (ticket_id,))
    conn.commit()
    conn.close()

# Export tickets to CSV
def export_tickets_to_csv():
    tickets = get_all_tickets()
    with open("tickets.csv", "w", newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["ID","Customer","Issue","Status","Assigned","Priority","Due Date"])
        for t in tickets:
            writer.writerow([t.id, t.name, t.issue, t.status, t.assigned, t.priority, t.due_date])


