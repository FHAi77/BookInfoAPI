from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager

from database import init_db
from models import Book, BookCreate, BookUpdate
from crud import get_all_books, get_book_by_id, create_book, update_book, delete_book


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时初始化数据库
    init_db()
    yield
    # 关闭时无需特殊处理


app = FastAPI(
    title="图书信息API",
    description="基于FastAPI和SQLite的图书信息管理接口",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
async def root():
    """根路径，返回API信息"""
    return {
        "message": "图书信息API服务",
        "docs": "/docs",
        "version": "1.0.0"
    }


@app.get("/books", response_model=list[Book])
async def list_books():
    """获取所有图书列表"""
    books = get_all_books()
    return books


@app.get("/books/{book_id}", response_model=Book)
async def get_book(book_id: int):
    """根据ID获取单本图书详情"""
    book = get_book_by_id(book_id)
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"图书ID {book_id} 不存在"
        )
    return book


@app.post("/books", response_model=Book, status_code=status.HTTP_201_CREATED)
async def add_book(book: BookCreate):
    """新增图书"""
    new_book = create_book(book)
    return new_book


@app.put("/books/{book_id}", response_model=Book)
async def modify_book(book_id: int, book: BookUpdate):
    """修改图书信息"""
    updated_book = update_book(book_id, book)
    if not updated_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"图书ID {book_id} 不存在"
        )
    return updated_book


@app.delete("/books/{book_id}")
async def remove_book(book_id: int):
    """删除图书"""
    success = delete_book(book_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"图书ID {book_id} 不存在"
        )
    return {"message": f"图书ID {book_id} 删除成功"}


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """全局异常处理"""
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": f"服务器内部错误: {str(exc)}"}
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
