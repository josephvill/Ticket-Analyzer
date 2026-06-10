#this program will analyze a CSV file containg support tickets

import csv

ticket_count=0 
open_count=0
closed_count=0
response_time_total=0
category_counts = {}

    
with open("practice.csv") as file:
    reader = csv.DictReader(file)

    for row in reader:

        category = row["category"]

        if category not in category_counts:
            category_counts[category] = 1
        else:
            category_counts[category]+=1

        ticket_count += 1

        try:
            response_time = int(row["response_time_hours"])
        except ValueError:
            print("This row has invalid response time data:", row)
            continue

        response_time_total += response_time
            
        
        if row["status"] == "Open":
            open_count += 1
        elif row["status"] == "Closed":
            closed_count += 1



#prints ticket report
print("\n===== Ticket Report =====\n")
print(f"Total Tickets: {ticket_count}")
print(f"Open Tickets: {open_count}")
print(f"Closed Tickets: {closed_count}")
print(f"Avg Response Time: {round(response_time_total/ticket_count, 2)}")

#prints how many tickets there are per category
print("\n===== Category Count =====\n")
for key, value in category_counts.items():
    print(key, ": ", value)

#writes this same data to a txt file
with open("ticket_report.txt", "w") as output:
    output.write("TICKET REPORT\n")
    output.write("-----------------\n")
    output.write(f"Total Tickets: {ticket_count}\n")
    output.write(f"Open Tickets: {open_count}\n")
    output.write(f"Closed Tickets: {closed_count}\n")
    output.write("\nCATEGORY COUNTS\n")
    output.write("-----------------\n")
    for key, value in category_counts.items():
        output.write(f"{key}: {value}\n")

