from ticket import Ticket
import database as db

def create_ticket():
    name = input("Enter customer name: ")
    issue = input("Enter issue: ")
    ticket = Ticket(name, issue)
    db.add_ticket(ticket)
    print(f"Ticket created successfully with ID {ticket.id}")

def view_tickets():
    tickets = db.get_all_tickets()
    for t in tickets:
        print(f"ID: {t[0]} | Customer: {t[1]} | Status: {t[3]} | Assigned To: {t[4]}\nIssue: {t[2]}\n")

def update_status():
    ticket_id = int(input("Enter ticket ID: "))
    status = input("Enter new status (Open/In Progress/Resolved): ")
    db.update_ticket_status(ticket_id, status)
    print("Status updated successfully!")

def assign_agent():
    ticket_id = int(input("Enter ticket ID: "))
    agent_name = input("Enter agent name: ")
    db.assign_ticket(ticket_id, agent_name)
    print("Agent assigned successfully!")

def menu():
    while True:
        print("\n--- Customer Support Ticket System ---")
        print("1. Create Ticket")
        print("2. View Tickets")
        print("3. Update Ticket Status")
        print("4. Assign Ticket to Agent")
        print("5. Exit")
        choice = input("Enter choice: ")

        if choice == '1':
            create_ticket()
        elif choice == '2':
            view_tickets()
        elif choice == '3':
            update_status()
        elif choice == '4':
            assign_agent()
        elif choice == '5':
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()
def create_ticket():
    name = input("Enter customer name: ")
    issue = input("Enter issue: ")
    priority = input("Enter priority (High/Medium/Low): ")
    due_date = input("Enter due date (YYYY-MM-DD, optional): ")
    ticket = Ticket(name, issue, priority, due_date)
    db.add_ticket(ticket)
    print(f"Ticket created successfully with ID {ticket.id}")

def search_ticket_menu():
    keyword = input("Enter ticket ID, customer name, or status to search: ")
    results = db.search_ticket(keyword)
    for t in results:
        print(f"ID: {t[0]} | Customer: {t[1]} | Status: {t[3]} | Assigned To: {t[4]} | Priority: {t[5]} | Due Date: {t[6]}\nIssue: {t[2]}\n")

def export_tickets_menu():
    db.export_tickets_to_csv()

    print("1. Create Ticket")
print("2. View Tickets")
print("3. Update Ticket Status")
print("4. Assign Ticket to Agent")
print("5. Search Ticket")
print("6. Export Tickets to CSV")
print("7. Exit")


from utils import send_email

send_email("agent@example.com", "New Ticket Assigned", f"Ticket ID {ticket.id} assigned to you")
