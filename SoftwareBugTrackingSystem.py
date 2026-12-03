#SoftwareBugTrackingSystem

project_name = input("Enter the project name: ")
bug_id = int(input("Enter the bug ID: "))
bug_description = input("Enter the bug description: ")
bug_severity_score = int(input("Enter the bug severity score: "))
bug_fixing_hrs = float(input("Enter the hours require to fix the bug: "))
hourly_rate = float(input("Enter hourly rate charged $: "))
bug_reproducible = input("Is the bug reproducible (Yes/No): ")


testingTime = 0.25 * bug_fixing_hrs
developmentTime = bug_fixing_hrs  + testingTime 
developmentCost = developmentTime * hourly_rate


if bug_severity_score >= 4:
    bug_is_critical = True
else:
    bug_is_critical = False


if developmentTime > 8:
    bugFixing_exceeds_8hrs = True
else:
    bugFixing_exceeds_8hrs = False


if developmentCost > 1000:
    Cost_exceeds1000 = True
else:
    Cost_exceeds1000 = False


if bug_is_critical and bug_reproducible.upper() == "YES":
    urgentAttention = True
else:
    urgentAttention = False


print("\n************BUG REPORT**************\n")
print(f"Project Name: {project_name}\nBug ID: {bug_id}\nBug Description: {bug_description}\n")
print(f"\nBug Severity Score: {bug_severity_score}\nIs Bug Critical: {bug_is_critical}")
print(f"Bug Fixing Requires More Than 8 hours? {bugFixing_exceeds_8hrs}\nBug Fixing Cost Exceeds $1000? {Cost_exceeds1000}")
print(f"Bug Requires Urgent Attention? {urgentAttention}\n")
print(f"Testing Time: {testingTime} hours")
print(f"Development Time: {developmentTime} hours")
print(f"Development Cost: ${developmentCost}\n")
print("**************************************")

    



