level = input("enter request priority(critical/high/normal):")
minutes = int(input("enter elapsed time in minutes:"))
if minutes < 0:
    print("Invalid elapsed time")
elif level == "critical" and minutes > 30:
    print("Go to the Technical Manager")
elif level == "high" and minutes > 120:
    print("SLA delay")
elif level == "normal" and minutes < 1440:
    print("in review")
elif level in ("critical" , "high" , "normal"):
    print("requires urgent follow-up")
else:
    print("invalid priority level")
