class Library:
    def __init__ (self, city, street, zip_code, open_hours, phone):
        self.city = city
        self.street = street
        self.zip_code = zip_code
        self.open_hours = open_hours
        self.phone = phone

    def __str__(self):
        return f"Library in {self.city}, {self.street}, ZIP: {self.zip_code}, Open: {self.open_hours}, Phone: {self.phone}"

class Employee:
    def __init__ (self, first_name, last_name, hire_date, birth_date, city, street, zip_code, phone):
        self.first_name = first_name
        self.last_name = last_name
        self.hire_date = hire_date
        self.birth_date = birth_date
        self.city = city
        self.street = street
        self.zip_code = zip_code
        self.phone = phone

    def __str__(self):
        return (f"{self.first_name} {self.last_name}, Hired: {self.hire_date}, Birth: {self.birth_date}, "
                f"Address: {self.street}, {self.city}, ZIP: {self.zip_code}, Phone: {self.phone}")
class Student:
    def __init__(self, first_name, last_name, birth_date, city, street):
        self.first_name = first_name
        self.last_name = last_name
        self.birth_date = birth_date
        self.city = city
        self.street = street

    def __str__(self):
        return f"Student: {self.first_name} {self.last_name}, Born: {self.birth_date}, Address: {self.city}, {self.street}"

class Book:
    def __init__ (self, library, publication_date, author_name, author_surname, number_of_pages):
        self.library = library
        self.publication_date = publication_date
        self.author_name = author_name
        self.author_surname = author_surname
        self.number_of_pages = number_of_pages

    def __str__(self):
        return (f"'Book by {self.author_name} {self.author_surname}, Pages: {self.number_of_pages}, "
                f"Published: {self.publication_date}, Library: [{self.library}]")
class Order:
    def __init__ (self, employee, student, books, order_date):
        self.employee = employee
        self.student = student
        self.books = books
        self.order_date = order_date

    def __str__(self):
        books_str = "\n  ".join(str(book) for book in self.books)
        return f"Order Date: {self.order_date}\nEmployee: {self.employee}\nStudent: {self.student}\nBooks:\n  {books_str}"

#  biblioteki
library1 = Library("Warsaw", "Main St 1", "00-001", "9-18", "123-456-789")
library2 = Library("Krakow", "Second St 5", "30-002", "10-17", "987-654-321")

#  książki
book1 = Book(library1, "2020-01-01", "Adam", "Kowalski", 200)
book2 = Book(library1, "2019-05-12", "Ewa", "Nowak", 150)
book3 = Book(library2, "2021-07-07", "Jan", "Wiśniewski", 300)
book4 = Book(library2, "2018-11-11", "Anna", "Kaczmarek", 250)
book5 = Book(library1, "2022-03-03", "Piotr", "Zieliński", 180)

#  pracownicyf
employee1 = Employee("Marek", "Szulc", "2015-06-01", "1990-02-02", "Warsaw", "Main St 10", "00-001", "111-222-333")
employee2 = Employee("Kasia", "Lewandowska", "2018-09-15", "1992-07-07", "Krakow", "Second St 20", "30-002", "222-333-444")
employee3 = Employee("Tomasz", "Wójcik", "2020-01-20", "1988-12-12", "Warsaw", "Main St 5", "00-002", "333-444-555")

#  studenci
student1 = Student("Ola", "Nowak", "2000-05-05", "Warsaw", "Maple St 3")
student2 = Student("Piotr", "Kowalczyk", "1999-08-08", "Krakow", "Pine St 8")
student3 = Student("Magda", "Wiśniewska", "2001-03-03", "Warsaw", "Oak St 12")

#  zamówienia
order1 = Order(employee1, student1, [book1, book2, book5], "2025-11-30")
order2 = Order(employee2, student2, [book3, book4], "2025-11-30")

# Wyświetlanie zamówień
print(order1)
print(order2)