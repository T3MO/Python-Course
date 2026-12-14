Catheter1 = int(input("შეიყვანეთ მართკუთხა სამკუთხედის კათეტის სიგრძე: "))
Catheter2 = int(input("შეიყვანეთ მართკუთხა სამკუთხედის კათეტის სიგრძე: "))
Hypotenuse = (Catheter1**2 + Catheter2**2)**0.5
Area = 0.5 * Catheter1 * Catheter2
print(f"ჰიპოთენუზის სიგრძე: {Hypotenuse}")
print(f"ფართობი: {Area}")

Seconds = int(input("შეიყვანეთ წამების რაოდენობა: "))
Hours = Seconds // 3600
Minutes = (Seconds % 3600) // 60
RemainingSeconds = Seconds % 60
print(f"საათები: {Hours}, წუთები: {Minutes}, წამები: {RemainingSeconds}")