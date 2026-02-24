from fastapi import Body, FastAPI

app=FastAPI()
books = [
    {'id':1,'title': 'A Brief History of Time', 'Author': 'Stephen Hawking', 'category': 'Science'},
    {'id':2,'title': 'The Selfish Gene', 'Author': 'Richard Dawkins', 'category': 'Biology'},
    {'id':3,'title': 'Cosmos', 'Author': 'Carl Sagan', 'category': 'Astronomy'},
    {'id':4,'title': 'The Elegant Universe', 'Author': 'Brian Greene', 'category': 'Physics'},
    {'id':5,'title': 'Silent Spring', 'Author': 'Rachel Carson', 'category': 'Science'},
    {'id':6,'title': 'The Origin of Species', 'Author': 'Charles Darwin', 'category': 'Evolution'},
    {'id': 7, 'title': 'The Gene: An Intimate History', 'Author': 'Siddhartha Mukherjee', 'category': 'Genetics'}

]

@app.get('/books')
async def read_all_books():
    return books

@app.get('/books/{book_id}')
async def read_book(book_id: int):
    for book in books:
        if book.get('id')==book_id:
            return book
    return {'message':f'specified book with id {book_id} not found'}

@app.get('/books/')
async def read_books_by_category(category:str):
    books_to_read=[]
    for book in books:
        if book.get('category').casefold() == category.casefold():
            books_to_read.append(book)
    return books_to_read

@app.get('/books/{book_author}/')
async def read_books_by_author_and_category(book_author:str,category: str):
    books_to_read=[]
    for book in books:
        if book.get('Author').casefold()==book_author.casefold() and book.get('category').casefold() == category.casefold():
            books_to_read.append(book)
    return books_to_read

@app.post('/books/create_book')
async def create_new_book(new_book=Body()):
    old_length=len(books)
    books.append(new_book)
    new_length=len(books)
    if new_length>old_length:
        return {'message':'sucessful in creating new book'}
    return {'message':'unsucessful in creating new book'} 

@app.put('/books/update_book')
async def update_book(update_book=Body()):
    for i in range(len(books)):
        if books[i].get('title').casefold()==update_book.get('title').casefold():
            books[i]=update_book
            return {'message':'sucessful in creating new book'}
@app.delete('/books/delete_book/{book_id}')
async def delete_book(book_id:int):
    for i in range(len(books)):
        if books[i].get('id') == book_id:
            books.pop(i)
            return {'message':'sucessfully deleted the book'}
@app.get('/health')
async def health_check():
    return {'message':'hello fastAPI'}