###
# Author: Jindong Liu
# Date: 2026-12-01 00:11:39
# Description: Exercise 3: Simple Book Management System
# Objective: Write a program to help users manage their personal book collection. The program should allow the user to add, remove, and search for books.
# Requirements:
# 1. User Input:
# The user will input commands like "ADD title, author", "REMOVE title", or "SEARCH title".
# Example:
# ADD The Great Gatsby, F. Scott Fitzgerald
# 2. Book List:
# The program should maintain a list of books, where each book is represented by a dictionary containing the book's title and author.
# 3. Adding Books:
# When adding a book, the program should check to see if the book already exists in the collection.
# 4. Removing Books:
# When removing a book, the program should verify that the book is in the list.
# 5. Searching for Books:
# When searching for a book, if found, the program should display "Book found: title by author". If the book is not found, it should display "Book not found".
# 6. Error Handling:
# If the user enters an incorrect command format, the program should prompt them with "Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author."
# ###
class Book_Management_System:
    def __init__(self):
        self.command = ""
        self.title = ""
        self.author = ""
        self.book_list = [{"Title":"The Great Gatsby","Author":"F. Scott Fitzgerald"}]
    
    def add(self):
        if self.is_exist():
            print(f"<{self.title}> already exists.")
        else:
            new_book = {"Title": self.title,"Author":self.author}
            #print(f"new-book is {new_book}")
            self.book_list.append(new_book)
            print(f"<{self.title}> add successfully!")
    def remove(self):
          if self.is_exist():
            # use loop to get value(author), in order to use "remove" method.
            for i in self.book_list:
                        if self.title == i.get("Title"):
                            author = i.get("Author")
                            self.book_list.remove({"Title":self.title,"Author":author})
                            print(f"<{self.title}> already remove successfully!")    
          else:
            print(f"<{self.title}> doesn't exist, and it cannot be removed.")


    def search(self):
        # index = self.book_list.index({"Title":self.title,"Author":self.author})，not find is valueError
        for book in self.book_list:
            title_value = book.get("Title")
            if self.title == title_value:
                print(f"Book found: {self.title} by {self.author}")
                return
        print(f"Book not found")

    # check the book exist or doesn't exist?
    def is_exist(self):
        for i in self.book_list:
            if self.title == i.get("Title"):
                return True
        return False

    # check the format of input
    def format_check(self,input):
        if input.startswith("ADD"):
            input_without_prefix = input.removeprefix("ADD")
            list = input_without_prefix.split(",")
            # check is or not provide the author?
            if len(list) < 2 :  
                 print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")
                 return
            self.title = list[0].strip()
            self.author = list[1].strip()
            #print("format is right.")
            self.add()
        elif input.startswith("REMOVE"):
           # delete the front and end space
           self.title = input.removeprefix("REMOVE").strip()
           #print("format is right.")
           self.remove()
        elif input.startswith("SEARCH"):
            self.title = input.removeprefix("SEARCH").strip()
            #print("format is right.")
            self.search()
        else:
            print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")

        print(f"The book collection includes {self.book_list}")
        print("-------------------------------------------------------")

# define a function, execute the whole flows.
def main():
    book = Book_Management_System()  
    
    while True:
        command = input("Please enter your command like \"ADD title, author\", \"REMOVE title\", or \"SEARCH title:")          
        book.format_check(command)

# start position
if __name__ == "__main__":
    main()