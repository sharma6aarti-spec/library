class Library :
    def __init__(self,books_list):
        self.books  = books_list
        self.lended_books = {}
        
    def display_books(self):
        print("\n Available Books:")
        for book in self.books:
            print(f"-  {book}")
        print()

    def lend_book(self,book_name,user):
        if book_name in self.books:
            if book_name not in self.lended_books:
                self.lended_books[book_name] = user
                print(f"You have successfully borrowed '{book_name}'.")
            else:
                print(f"Sorry, '{book_name}' is already lent to {self.lended_books[book_name]}.")
        else:
            print(f"Sorry, '{book_name}' is not available in the library.")   
    def add_book(self,book_name):
        self.books.append(book_name)
        print(f"'{book_name}' has been added to the library.")
    def return_book(self,book_name):
        if book_name in self.lended_books:
            del self.lended_books[book_name]
            print(f"'{book_name}' has been returned. Thank you!")
        else:
            print(f"'{book_name}' was not lent out.")
my_library = Library(["rich dad poor dad","ronaldo biography","history of india","python program"])

while True:
    print("Welcome to the Library Management System")
    print("1. Display Books")
    print("2. Lend a Book")
    print("3. Add a Book")
    print("4. Return a Book")
    print("5. Exit")
    
    choice = input("Enter your choice (1-5): ")
    
    if choice == '1':
        my_library.display_books()
    elif choice == '2':
        book_name = input("Enter the name of the book you want to lend: ")
        user = input("Enter your name: ")
        my_library.lend_book(book_name, user)
    elif choice == '3':
        book_name = input("Enter the name of the book you want to add: ")
        my_library.add_book(book_name)
    elif choice == '4':
        book_name = input("Enter the name of the book you want to return: ")
        my_library.return_book(book_name)
    elif choice == '5':
        print("THANKS FOR USING THIS ")
        print("--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ")
        break
    else:
        print("Invalid choice. Please try again.")
    











    
    print()

