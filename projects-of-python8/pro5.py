tickets = [    "T100|normal",    "T101|urgent",    "T102|normal",    "T103|urgent",    "T104|normal"]
urgent_tickets = []
normal_tickets = []
for ticket in tickets:
    parts = ticket.split('|')
    ticket_id = parts[0]
    priority = parts[1]
    if priority == "urgent":
        urgent_tickets.append(ticket_id)
    else:
        normal_tickets.append(ticket_id)
queue = urgent_tickets + normal_tickets
completed_tickets = []
while len(queue) > 0:
    current_ticket = queue.pop(0)
    completed_tickets.append(current_ticket)
print('completed tickets:' , completed_tickets)
print('number of completed tickets:' , len(completed_tickets))