# Frontend - React + Vite + TypeScript + Tailwind CSS

Phần frontend của dự án được khởi tạo bằng **Vite**, sử dụng **React**, **TypeScript** và **Tailwind CSS v4** cho giao diện người dùng.

## Công nghệ & Phiên bản sử dụng

| Công nghệ / Thư viện | Phiên bản | Mô tả |
| :--- | :--- | :--- |
| **React** | 19.2.7 | Thư viện xây dựng giao diện người dùng |
| **Vite** | 8.1.1 | Công cụ build frontend thế hệ mới (siêu nhanh) |
| **TypeScript** | ~6.0.2 | Siêu ngôn ngữ hỗ trợ kiểm tra kiểu dữ liệu tĩnh |
| **Tailwind CSS** | v4.0 (bằng `@tailwindcss/vite`) | Utility-first CSS framework tích hợp trực tiếp vào Vite |

---

## Hướng dẫn cài đặt và chạy cục bộ (Local Development)

### 1. Cài đặt các thư viện (Dependencies)
Mở terminal tại thư mục `frontend/` và chạy lệnh:
```bash
npm install
```

### 2. Khởi chạy dự án ở môi trường phát triển (Development)
Chạy lệnh sau để khởi động Vite Development Server:
```bash
npm run dev
```
Mặc định dự án sẽ khởi chạy tại: `http://localhost:5173`

### 3. Build dự án để production (Production Build)
Chạy lệnh sau để kiểm tra lỗi TypeScript và đóng gói dự án:
```bash
npm run build
```
Kết quả đóng gói sẽ được tạo ra tại thư mục `frontend/dist/`.

---

## Cấu trúc thư mục Frontend
- **`src/main.tsx`**: File entrypoint chính của ứng dụng React.
- **`src/App.tsx`**: Component chính chứa giao diện trang chủ.
- **`src/index.css`**: CSS toàn cục, nơi nạp cấu hình và import thư viện Tailwind CSS (`@import "tailwindcss";`).
- **`vite.config.ts`**: Cấu hình Vite, được cấu hình plugin hỗ trợ React (`@vitejs/plugin-react`) và Tailwind CSS (`@tailwindcss/vite`).
