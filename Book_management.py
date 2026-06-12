Books = [] 
while True:
    print("1. Create a Book")
    print("2. List of Books")
    print("3. Sell a Book")
    print("4. Update Book List")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if(choice == 5):
        print("Close The Shop")
        break

    if(choice == 1):
        print (f"{'*'*60}")
        print(f"{'-'*15} Create a Book {'-'*15}")
        print(f"{'*'*60}")

        book_name = input("Enter Book Name: ")
        book_author = input("Enter Boook Author: ")
        book_price = float(input("Enter Book Price: "))
        book_qty = int(input("Enter Book Qty: "))

        new_book = {
            "book_name": book_name,
            "book_author": book_author,
            "book_price": book_price,
            "book_qty": book_qty
        }
        Books.append(new_book)
        print(f"{book_name} Successfully Added ")
        print("1. Back")
        print("5. Exit")
        choice_add = int(input("Enter your choice: "))
        if(choice_add == 5):
            print("Close The Shop")
            break

    if(choice == 2):
        print (f"{'*'*60}")
        print(f"{'-'*15} Create a Book {'-'*15}")
        print(f"{'*'*60}")

        print(f"{'Book Name':<20} {'Author Name':<20} {'Book Price':<20} {'Book Qty':<20}")
        for book in Books:
            print(f"{book['book_name']:<20} {book['book_author']:<20} {book['book_price']:<20} {book['book_qty']:<20}")
            print("1. Back")
            print("5. Exit")
        choice_add = int(input("Enter your choice: "))
        if(choice_add == 5):
            print("Close The Shop")
            break

    if (choice_add == 3):
        found = False
        print (f"{'*'*60}")
        print(f"{'-'*15} Sell a Book {'-'*15}")
        print(f"{'*'*60}")

        search_book_name = input("Enter Book Name: ")
        for book in Books:
            print = ("looped")
            book_name = book["book_name"]
            if("search_book_name == book_name"):
                found = True
                print("Found Book")

                sell_qty = int(input("Enter sell qty: "))
                if(sell_qty <= book["book_qty"]):
                    book["book_qty"] -= sell_qty
                break
            if (found == False):
                print("Book Not Found")    
        
            print("1. Back")
            print("5. Exit")
            choice_sell = int(input("Enter your choice: "))
            if(choice_sell == 5):
                print("Close The Shop")
                break
    if (choice_add == 4):
        found = False
        print (f"{'*'*60}")
        print(f"{'-'*15} Update a Book {'-'*15}")
        print(f"{'*'*60}")

        search_book_name = input("Enter Book Name: ")
        for book in Books:
            print = ("looped")
            book_name = book["book_name"]
            if("search_book_name == book_name"):
                found = True
                print("Found Book")

                update_qty = int(input("Enter Update qty: "))
                if(update_qty > 0):
                    book["book_qty"] + update_qty
                break
            if (found == False):
                print("Book Not Found")

            print("1. Back")
            print("5. Exit")
            choice_sell = int(input("Enter your choice: "))
            if(choice_sell == 5):
                print("Close The Shop")
                break

   






        