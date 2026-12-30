# Python Project

## 1. Giới thiệu dự án

Ứng dụng web được phát triển với Python và FastAPI làm Backend, HTML5, CSS3 và Jinja2 làm Frontend.

Dự án sử dụng PostgreSQL để lưu trữ dữ liệu và Docker Compose để quản lý môi trường phát triển, giúp đảm bảo tính nhất quán và thuận tiện cho việc triển khai.

## 2. Công nghệ sử dụng

| Công nghệ | Mô tả |
|---|---|
| Python 3.12 | Ngôn ngữ lập trình Backend |
| FastAPI | Framework Backend và xây dựng REST API |
| Pydantic | Kiểm tra và xác thực dữ liệu |
| SQLAlchemy | ORM và tương tác với cơ sở dữ liệu |
| Uvicorn | Máy chủ ASGI |
| HTML5 | Xây dựng cấu trúc giao diện |
| CSS3 | Thiết kế và định dạng giao diện |
| Jinja2 | Hiển thị HTML phía máy chủ |
| PostgreSQL 17 | Hệ quản trị cơ sở dữ liệu quan hệ |
| Docker | Đóng gói ứng dụng thành container |
| Docker Compose | Quản lý các container |
| Git | Quản lý phiên bản mã nguồn |
| GitHub | Lưu trữ mã nguồn |

Frontend sử dụng HTML5, CSS3 và Jinja2, không sử dụng JavaScript.

## 3. Tải dự án về máy

Sao chép repository về máy:

```bash
git clone <REPOSITORY_URL>
cd python-project
```

## 4. Cấu hình môi trường

Tạo file `.env` tại thư mục gốc của dự án bằng cách sao chép từ file `.env.example`.

Cấu hình các biến môi trường trong `.env` theo thiết lập cơ sở dữ liệu của bạn.

Ví dụ:

```env
POSTGRES_USER=your_username
POSTGRES_PASSWORD=your_password
POSTGRES_DB=your_database

DB_HOST=db
DB_PORT=5432

DATABASE_URL=postgresql+psycopg://${POSTGRES_USER}:${POSTGRES_PASSWORD}@${DB_HOST}:${DB_PORT}/${DB_NAME}
```

Không đưa file `.env` chứa thông tin nhạy cảm lên GitHub.

## 5. Khởi chạy Docker

Build và khởi chạy các container:

```bash
docker compose up --build -d
```

Kiểm tra trạng thái các container:

```bash
docker compose ps
```

## 6. Truy cập ứng dụng

Sau khi các container Docker khởi chạy thành công, truy cập ứng dụng thông qua các đường dẫn sau:

- **Ứng dụng Web:** http://localhost:8000
- **Swagger UI (Tài liệu API):** http://localhost:8000/docs
- **ReDoc (Tài liệu API):** http://localhost:8000/redoc

## 7. Kết nối cơ sở dữ liệu

PostgreSQL được chạy trong Docker container.

Để kết nối cơ sở dữ liệu từ máy tính bên ngoài Docker, sử dụng các thông tin sau:

| Thông tin | Giá trị |
|---|---|
| Máy chủ | localhost |
| Cổng kết nối | 5434 |
| Tên người dùng | POSTGRES_USER |
| Mật khẩu | POSTGRES_PASSWORD |
| Tên cơ sở dữ liệu | POSTGRES_DB |

Các giá trị tên người dùng, mật khẩu và tên cơ sở dữ liệu được cấu hình trong file `.env`.

## 8. Dừng Docker

Dừng các container:

```bash
docker compose down
```

Dừng các container và xóa dữ liệu cơ sở dữ liệu được lưu trong Docker volume:

```bash
docker compose down -v
```

**Lưu ý:** Lệnh `docker compose down -v` sẽ xóa dữ liệu PostgreSQL được lưu trong Docker volume. Hãy cân nhắc trước khi sử dụng.