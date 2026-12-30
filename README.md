# Python Project

## 1. Project Overview

Web application được phát triển với Python và FastAPI làm Backend, HTML5, CSS3 và Jinja2 làm Frontend.

Dự án sử dụng PostgreSQL để lưu trữ dữ liệu và Docker Compose để quản lý môi trường phát triển, giúp đảm bảo tính nhất quán giữa các môi trường và thuận tiện cho việc triển khai sau này.

## 2. Tech Stack

| Technology | Description |
|---|---|
| Python 3.12 | Backend Programming Language |
| FastAPI | Backend Framework & REST API |
| Pydantic | Data Validation |
| SQLAlchemy | ORM & Database Interaction |
| Uvicorn | ASGI Web Server |
| HTML5 | Frontend Structure |
| CSS3 | Frontend Styling |
| Jinja2 | Server-Side HTML Rendering |
| PostgreSQL 17 | Relational Database |
| Docker | Application Containerization |
| Docker Compose | Container Management |
| Git | Version Control |
| GitHub | Source Code Hosting |

Frontend sử dụng HTML5, CSS3 và Jinja2, không sử dụng JavaScript.

## 3. Clone Project

```bash
git clone <REPOSITORY_URL>
cd python-project
```

## 4. Environment Configuration

Tạo file `.env` tại thư mục gốc project:

```env
DATABASE_URL=postgresql+psycopg://myuser:mypassword@db:5432/mydb
```

## 5. Run Docker

Build và khởi chạy các container:

```bash
docker compose up --build -d
```

Kiểm tra trạng thái:

```bash
docker compose ps
```

## 6. Access Application

- Web Application: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 7. Stop Docker

```bash
docker compose down
```

