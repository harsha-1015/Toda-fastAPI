from typing import Optional
from fastapi import Body, FastAPI, Path, Query, HTTPException
from pydantic import BaseModel, Field
from starlette import status
app=FastAPI()

class Book:
    id: int
    title:str
    author:str
    description:str
    rating:int
    published_year:int

    def __init__(self,id,title,author,description,rating,published_year):
        self.id=id
        self.title=title
        self.author=author
        self.description=description
        self.rating=rating
        self.published_year=published_year

class book_request(BaseModel):
    id:Optional[int]= Field(description='ID is not needed at create', default=None)
    title:str=Field(min_length=3)
    author:str=Field(min_length=1)
    description:str=Field(min_length=1, max_length=100)
    rating:int=Field(gt=0,lt=6)
    published_year:int

    model_config={
        'json_schema_extra':{
            'example':{
                'title':'A New Book',
                'author':'Author Name',
                'description':'Description of the Book',
                'rating':4,
                'published_year':2012
            }
        }
    }

books=[
    Book(1, 'The Alchemist', 'Paulo Coelho', 'A journey of a shepherd discovering his destiny.', 5,2012),
    Book(2, '1984', 'George Orwell', 'A dystopian story about surveillance and control.', 1,1984),
    Book(3, 'To Kill a Mockingbird', 'Harper Lee', 'A novel about justice, racism, and moral growth.', 5,1999),
    Book(4, 'The Hobbit', 'J.R.R. Tolkien', 'An adventure of Bilbo Baggins in Middle-earth.', 2,1986),
    Book(5, 'Sapiens', 'Yuval Noah Harari', 'A brief history of humankind and civilization.', 3,1957),
    Book(6, 'Atomic Habits', 'James Clear', 'Practical guide to building good habits and breaking bad ones.', 4,2010)

]

@app.get('/books',status_code=status.HTTP_200_OK)
async def read_all_books():
    return books


@app.post('/create_book',status_code=status.HTTP_201_CREATED)
async def create_book(book_request: book_request):
    new_book=Book(**book_request.model_dump())
    books.append(find_book_id(new_book))

@app.get('/books/{book_id}',status_code=status.HTTP_200_OK)
async def read_book(book_id:int=Path(gt=0)):
    for book in books:
        if book.id==book_id:
            return book
    raise HTTPException(status_code=404,detail='item not found')
        
@app.get('/books/publised year/',status_code=status.HTTP_200_OK)
async def read_book_by_published_year(book_year:int):
    print("inside")
    books_by_year=[]
    for book in books:
        print(book.title)
        if book.published_year==book_year:
            books_by_year.append(book)
    return books_by_year

@app.get('/books/',status_code=status.HTTP_200_OK)
async def read_book_by_rating(book_rating:int=Query(gt=0,lt=6)):
    books_rating=[]
    for book in books:
        if book.rating==book_rating:
            books_rating.append(book)
    return books_rating



@app.put('/books/update_book',status_code=status.HTTP_204_NO_CONTENT)
async def update_book(update_book:book_request):
    for i in range(len(books)):
        if books[i].id==update_book.id:
            books[i]=update_book
            return books[update_book.id-1]
    raise HTTPException(status_code=404,detail='item not found')
        

@app.delete('/books/{book_id}',status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id:int=Path(gt=0)):
    for i in range(len(books)):
        if books[i].id==book_id:
            books.pop(i)
            return f"successful in deleting book with id {book_id}"
    return f"book not found with id {book_id}"

def find_book_id(book:Book):
    book.id=1 if len(books)==0 else books[-1].id+1
    return book