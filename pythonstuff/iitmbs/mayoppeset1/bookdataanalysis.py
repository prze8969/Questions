def get_short_books(book_data:list) -> set:
    """Returns the list of ISBNs of the books with pages less than 200."""
    ansl=[]
    for i in book_data:
        if i[1]<200:
            ansl.append(i[0])
    anss = set(ansl)
    print(anss)
    

def get_medium_books(book_data:list) -> set:
    """Returns the list of isbns of the books with pages Between 200 and 500(inclusive)."""
    print({isbn for isbn,page,*_ in books_data if page>=200 and page<=500})
    

def get_pages_by_isbn(book_data:list, isbn: str) -> int:
    """Returns the number of pages in the book given the ISBN."""
    
    

def count_by_language(book_data:list) -> dict:
    """Returns a dict with the languages as keys and the number of books of that language as values."""
    ...
    

def total_pages_in_genre_lang(book_data:list, genre:str, lang:str) -> int:
    """Returns the total number of pages from all the books with the given genre and language."""
    ...


books_data = [
    ("978-3-16-148410-0", 150, "English", "Thriller"),
    ("978-0-14-103620-2", 450, "Tamil", "Fantasy"),
    ("978-1-4028-9467-2", 200, "English", "Fiction"),
    ("978-0-393-04002-2", 350, "Hindi", "History"),
    ("978-0-06-112008-4", 300, "English", "Fiction"),
    ("978-1-60413-970-0", 175, "Bengali", "Mystery"),
    ("978-0-7432-7356-5", 420, "English", "Science Fiction"),
    ("978-1-56619-909-4", 100, "Tamil", "Romance"),
    ("978-1-4088-4994-7", 270, "Telugu", "Biography"),
    ("978-0-374-53243-2", 540, "English", "Thriller")
    ]
get_short_books(books_data)
get_medium_books(books_data)