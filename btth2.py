from fastapi import FastAPI

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True,
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": True,
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True,
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": False,
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": False,
    },
]

app = FastAPI()


@app.get("/books/available")
def get_book_true():
    is_available = True
    available_book = []
    for book in books:
        if book["is_available"] == True:
            available_book.append(book)
    return available_book


@app.get("/books/borrowed")
def get_book_borrowed():
    is_available = True
    available_book = []
    for book in books:
        if book["is_available"] == False:
            available_book.append(book)
    return available_book
