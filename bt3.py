from fastapi import FastAPI
import uvicorn 


app = FastAPI(title="Thống kê dữ liệu sách trong thư viện")


books = [
    {"id": 1, "title": "Python Programming", "author": "John Doe", "category": "programming", "year": 2020, "is_available": True},
    {"id": 2, "title": "Web Development with Django", "author": "Jane Smith", "category": "web", "year": 2021, "is_available": False},
    {"id": 3, "title": "Database Systems", "author": "Alice Brown", "category": "database", "year": 2019, "is_available": True},
    {"id": 4, "title": "Introduction to Networks", "author": "Bob White", "category": "network", "year": 2018, "is_available": True},
    {"id": 5, "title": "Advanced Python", "author": "John Doe", "category": "programming", "year": 2022, "is_available": False},
    {"id": 6, "title": "FastAPI Basic", "author": "Nguyen Van A", "category": "web", "year": 2023, "is_available": True},
]

@app.get("/books/statistics")
def get_statistics():
  
    total_books = len(books)
    
   
    available_books = sum(1 for book in books if book.get("is_available") is True)
    
    
    borrowed_books = sum(1 for book in books if book.get("is_available") is False)
    
    
    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }


@app.get("/books/categories")
def get_categories():
    categories_set = set()
    categories_list = []
    

    for book in books:
        cat = book.get("category")
        if cat and cat not in categories_set:
            categories_set.add(cat)
            categories_list.append(cat)
            
    return {
        "categories": categories_list
    }

@app.get("/books/latest")
def get_latest_book():
   
    if not books:
        return {"message": "No books available"}

    latest_book = max(books, key=lambda x: x.get("year", 0))
    return latest_book


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)