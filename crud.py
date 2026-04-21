from typing import List, Optional
import sqlite3
from database import get_db
from models import BookCreate, BookUpdate


def get_book_by_id(book_id: int) -> Optional[dict]:
    """根据ID获取单本图书"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None


def get_all_books() -> List[dict]:
    """获取所有图书列表"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM books ORDER BY id DESC")
        rows = cursor.fetchall()
        return [dict(row) for row in rows]


def create_book(book: BookCreate) -> dict:
    """创建新图书"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO books (title, author, price) VALUES (?, ?, ?)",
            (book.title, book.author, book.price)
        )
        conn.commit()
        book_id = cursor.lastrowid
        
        cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
        row = cursor.fetchone()
        return dict(row)


def update_book(book_id: int, book: BookUpdate) -> Optional[dict]:
    """更新图书信息"""
    with get_db() as conn:
        cursor = conn.cursor()
        
        # 先检查图书是否存在
        cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
        if not cursor.fetchone():
            return None
        
        # 构建更新字段
        update_fields = []
        values = []
        
        if book.title is not None:
            update_fields.append("title = ?")
            values.append(book.title)
        if book.author is not None:
            update_fields.append("author = ?")
            values.append(book.author)
        if book.price is not None:
            update_fields.append("price = ?")
            values.append(book.price)
        
        if not update_fields:
            # 没有要更新的字段，返回当前数据
            cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
            return dict(cursor.fetchone())
        
        values.append(book_id)
        sql = f"UPDATE books SET {', '.join(update_fields)} WHERE id = ?"
        cursor.execute(sql, values)
        conn.commit()
        
        cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
        return dict(cursor.fetchone())


def delete_book(book_id: int) -> bool:
    """删除图书"""
    with get_db() as conn:
        cursor = conn.cursor()
        
        # 先检查图书是否存在
        cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
        if not cursor.fetchone():
            return False
        
        cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
        conn.commit()
        return True
