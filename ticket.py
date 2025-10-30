class Ticket:
    def __init__(self, name, issue, priority, due_date):
        self.name = name
        self.issue = issue
        self.priority = priority
        self.due_date = due_date
        self.status = "Open"
        self.assigned = "Unassigned"
        self.id = None  # Will be set from DB



