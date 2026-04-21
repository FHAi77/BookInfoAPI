# 图书信息API

基于 Python + FastAPI + SQLite 实现的轻量级图书信息管理后端服务。

## 功能特性

- **数据存储**：使用 SQLite 本地文件数据库，无需额外配置，重启服务数据不丢失
- **查询功能**：支持查询所有图书列表、根据ID查询单本图书详情
- **新增功能**：支持添加新图书信息
- **修改功能**：支持根据ID更新图书信息
- **删除功能**：支持根据ID删除图书
- **异常处理**：针对图书不存在、参数缺失等场景返回友好提示

## 项目结构

```
bookinfoapi/
├── main.py           # FastAPI 应用主入口
├── database.py       # 数据库连接和初始化
├── models.py         # Pydantic 数据模型
├── crud.py           # 数据库CRUD操作
├── requirements.txt  # 依赖包列表
└── README.md         # 项目说明文档
```

## 安装与运行

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 启动服务

```bash
python main.py
```

或使用 uvicorn 直接启动：

```bash
uvicorn main:app --reload
```

### 3. 访问API文档

启动后访问 http://127.0.0.1:8000/docs 查看自动生成的 Swagger UI 文档。

## API 接口说明

### 基础信息

- 基础URL: `http://127.0.0.1:8000`
- 文档地址: `http://127.0.0.1:8000/docs`

### 接口列表

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/` | 获取API信息 |
| GET | `/books` | 获取所有图书列表 |
| GET | `/books/{book_id}` | 根据ID获取图书详情 |
| POST | `/books` | 新增图书 |
| PUT | `/books/{book_id}` | 更新图书信息 |
| DELETE | `/books/{book_id}` | 删除图书 |

### 请求/响应示例

#### 新增图书 (POST /books)

**请求体：**
```json
{
    "title": "Python编程从入门到实践",
    "author": "埃里克·马瑟斯",
    "price": 89.00
}
```

**响应：**
```json
{
    "id": 1,
    "title": "Python编程从入门到实践",
    "author": "埃里克·马瑟斯",
    "price": 89.00
}
```

#### 获取图书列表 (GET /books)

**响应：**
```json
[
    {
        "id": 1,
        "title": "Python编程从入门到实践",
        "author": "埃里克·马瑟斯",
        "price": 89.00
    }
]
```

#### 更新图书 (PUT /books/1)

**请求体：**
```json
{
    "price": 79.00
}
```

#### 删除图书 (DELETE /books/1)

**响应：**
```json
{
    "message": "图书ID 1 删除成功"
}
```

## 数据模型

### Book (图书)

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | integer | 自动 | 图书唯一标识 |
| title | string | 是 | 书名，1-200字符 |
| author | string | 是 | 作者，1-100字符 |
| price | float | 是 | 价格，必须大于0 |

## 异常处理

API 针对以下场景返回相应的错误信息：

- **404 Not Found**: 图书ID不存在
- **422 Validation Error**: 请求参数格式错误或缺失
- **500 Internal Server Error**: 服务器内部错误
