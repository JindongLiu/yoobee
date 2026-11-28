###  Software Bug Tracking System 
# Ask the user to enter the project name, bug ID, and bug description . 
# 1. User input
# Ask for the bug severity score (1–5). 
# Ask for the estimated hours required to fix the bug. 
# Ask for the developer's hourly rate. 
# Ask whether the bug is reproducible (yes or no). 
def bug_tracking():
    project_name = input("Enter your project name: ")
    bug_id = input("Enter bug ID: ")
    bug_description = input("Enter bug description: ")
    severity = int(input("Enter bug severity (1-5) score: "))
    fixing_hours = float(input("Enter estimated fixing hours: "))
    hourly_rate = float(input("Enter developer's hourly rate: "))
    reproducible = input("Is the bug reproducible (yes/no)? ")

    # Calculate the estimated fixing cost. 
    fixing_cost = fixing_hours * hourly_rate
    print("\n----------------Input results--------------------------")
    print(f"the fixing cost is = ${fixing_cost:.2f}")

    # Calculate testing time as 25% of the fixing hours.
    testing_hours = fixing_hours * 0.25
    print(f"Testing time: {testing_hours} hours") 

    # Calculate the total estimated development time and cost, including testing. 
    total_hours = fixing_hours + testing_hours
    total_cost = total_hours * hourly_rate

    print(f"Total development time: {total_hours} hours")
    print(f"Total estimated cost: ${total_cost:.2f}")

    # 9.Use comparison operators to determine whether: 使用对比操作
    is_critical = severity >= 4
    is_long_fix = fixing_hours > 8
    is_expensive = total_cost > 1000
    is_urgent = is_critical and reproducible == "yes"

    print(f"Critical bug: {is_critical}")
    print(f"Fixing requires more than 8 hours: {is_long_fix}")
    print(f"Total cost exceeds $1000: {is_expensive}")
    print(f"Requires urgent attention: {is_urgent}")

    # Display a formatted bug report using f-strings
    print(f"Project Name: {project_name}")
    print(f"Bug ID: {bug_id}")
    print(f"Bug Description: {bug_description}")
    print(f"Severity Score: {severity}")
    print(f"Reproducible: {reproducible}")
    print(f"Fixing Hours: {fixing_hours}")
    print(f"Hourly Rate: ${hourly_rate:.2f}")
    print(f"Fixing Cost: ${fixing_cost:.2f}")
    print(f"Testing Hours: {testing_hours}")
    print(f"Total Development Time: {total_hours} hours")
    print(f"Total Estimated Cost: ${total_cost:.2f}")
    print(f"Critical Bug: {is_critical}")
    print(f"Fixing Hours Over 8: {is_long_fix}")
    print(f"Cost Over $1000: {is_expensive}")
    print(f"Requires Urgent Attention: {is_urgent}")
    print("----------------End of Bug Report--------------------------")


bug_tracking()