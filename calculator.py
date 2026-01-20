def calculator():
    print("Απλός Υπολογιστής")
    print("Επέλεξε πράξη:")
    print("1. Πρόσθεση (+)")
    print("2. Αφαίρεση (-)")
    print("3. Πολλαπλασιασμός (*)")
    print("4. Διαίρεση (/)")
    print("5. Έξοδος")

    while True:
        choice = input("\nΔώσε επιλογή (1-5): ")

        if choice == "5":
            print("Έξοδος από τον υπολογιστή 👋")
            break

        if choice not in ("1", "2", "3", "4"):
            print("❌ Λάθος επιλογή")
            continue

        try:
            num1 = float(input("Δώσε τον πρώτο αριθμό: "))
            num2 = float(input("Δώσε τον δεύτερο αριθμό: "))
        except ValueError:
            print("❌ Πρέπει να δώσεις αριθμούς")
            continue

        if choice == "1":
            print("Αποτέλεσμα:", num1 + num2)

        elif choice == "2":
            print("Αποτέλεσμα:", num1 - num2)

        elif choice == "3":
            print("Αποτέλεσμα:", num1 * num2)

        elif choice == "4":
            if num2 == 0:
                print("❌ Δεν επιτρέπεται διαίρεση με το μηδέν")
            else:
                print("Αποτέλεσμα:", num1 / num2)


calculator()
