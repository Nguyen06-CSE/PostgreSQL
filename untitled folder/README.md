# Full-Stack Project Template (React + FastAPI + PostgreSQL)

Dự án này là một mẫu (template) dự án Full-Stack sử dụng React cho Frontend, FastAPI cho Backend và PostgreSQL làm Database thông qua Docker.

## Cấu trúc thư mục (Project Structure)
```
├── .env.example             # File mẫu biến môi trường (KHÔNG commit .env)
├── .gitignore               # Các file/thư mục bị bỏ qua bởi Git
├── docker-compose.yml       # Cấu hình Docker Compose chạy Database & pgAdmin
├── README.md                # Tài liệu hướng dẫn chung của dự án
├── backend/                 # Mã nguồn Backend (FastAPI)
│   ├── app/
│   │   └── main.py
│   ├── Dockerfile
│   ├── requirements.txt
│   └── README.md
└── frontend/                # Mã nguồn Frontend (React + Vite + TS + Tailwind)
    ├── src/
    ├── package.json
    └── README.md
```

## Yêu cầu hệ thống (Prerequisites)

Để khởi chạy dự án này, bạn cần cài đặt các công cụ sau trên máy:

| Phần mềm | Phiên bản khuyến nghị | Link tải |
| :--- | :--- | :--- |
| **Docker & Docker Desktop** | >= 24.x (Compose v2) | [Download Docker](https://www.docker.com/products/docker-desktop/) |
| **Node.js** | >= 18.x LTS (khuyên dùng v20) | [Download Node.js](https://nodejs.org/) |
| **Python** | >= 3.10 (khuyên dùng 3.11 hoặc 3.12) | [Download Python](https://www.python.org/downloads/) |

---

## Hướng dẫn thiết lập lần đầu (First-time Setup)

### Bước 1: Clone repository
```bash
git clone <URL_REPOSITORY_CUA_BAN>
cd <ten-thu-muc>
```

### Bước 2: Cấu hình biến môi trường
```bash
# Copy file mẫu và điền thông tin thực tế
cp .env.example .env
# Mở file .env và chỉnh sửa nếu cần
```

### Bước 3: Khởi chạy Database (Docker)
Mở terminal tại thư mục gốc và chạy:
```bash
docker compose up -d
```
- **PostgreSQL Database**: `localhost:5432`
  - User: `postgres` | Password: `postgrespassword` | Database: `mydatabase`
- **pgAdmin (Web UI)**: `http://localhost:5050`
  - Email: `admin@admin.com` | Password: `adminpassword`

Viết SQL trục tiếp trên terminal bằng CLI của PostgreSQL
```bash
docker exec -it postgres_db psql -U postgres -d mydatabase
```
```
# các lệnh tắt trong psql
\dt : Hiển thị danh sách tất cả các bảng (tables) đang có trong database.
\d <tên_bảng> : Xem cấu trúc chi tiết của một bảng (ví dụ: \d test_table).
\l : Hiển thị danh sách tất cả cơ sở dữ liệu.
\c <tên_db> : Chuyển sang cơ sở dữ liệu khác (ví dụ: \c edumanage).
\q : Thoát khỏi psql để quay lại Terminal .
```

Để dừng database:
```bash
docker compose down
```

### Bước 4: Cài đặt và chạy Backend
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # Windows: .\venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
- API: `http://localhost:8000`
- Swagger UI: `http://localhost:8000/docs`

### Bước 5: Cài đặt và chạy Frontend
```bash
cd frontend
npm install
npm run dev
```
- Frontend: `http://localhost:5173`

---

## Xem thêm

- [Backend README](backend/README.md)
- [Frontend README](frontend/README.md)
