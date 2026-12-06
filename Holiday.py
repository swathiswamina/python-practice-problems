date= input()
day = int(date[0:2])
month = int(date[3:5])
months = [31, 28, 31, 30, 31, 30,31, 31, 30, 31, 30, 31]
weekdays = ["Thursday", "Friday", "Saturday","Sunday", "Monday", "Tuesday", "Wednesday"]
if month < 1 or month > 12:
    print("Invalid Date")
elif day < 1 or day > months[month - 1]:
    print("Invalid Date")
else:
    total = day
    for i in range(month - 1):
        total = total + months[i]
    position = (total - 1) % 7
    weekday = weekdays[position]
    if position == 2 or position == 3:
        print(weekday, "Day", total, "Holiday")
    else:
        print(weekday, "Day", total, "Working")
