from pydantic import BaseModel, Field
from typing import Optional


class BookBase(BaseModel):
    """图书基础模型"""
    title: str = Field(..., min_length=1, max_length=200, description="书名")
    author: str = Field(..., min_length=1, max_length=100, description="作者")
    price: float = Field(..., gt=0, description="价格")


class BookCreate(BookBase):
    """创建图书请求模型"""
    pass


class BookUpdate(BaseModel):
    """更新图书请求模型"""
    title: Optional[str] = Field(None, min_length=1, max_length=200, description="书名")
    author: Optional[str] = Field(None, min_length=1, max_length=100, description="作者")
    price: Optional[float] = Field(None, gt=0, description="价格")


class Book(BookBase):
    """图书完整模型（包含ID）"""
    id: int = Field(..., description="图书ID")
    
    class Config:
        from_attributes = True
