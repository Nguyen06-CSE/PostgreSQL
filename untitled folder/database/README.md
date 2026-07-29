## các thực thể trong project

Bảng	    Vai trò
roles	    Danh sách vai trò: admin, lecturer, student
users	    Tài khoản đăng nhập (dùng chung cho mọi vai trò)
departments	Khoa/bộ môn
lecturers	Hồ sơ giảng viên (liên kết với users)
students	Hồ sơ sinh viên (liên kết với users)
courses	    Môn học (thuộc 1 khoa)
classes	    Lớp học phần mở theo học kỳ (thuộc 1 môn, 1 giảng viên)
enrollments	Sinh viên đăng ký lớp (bảng trung gian many-to-many)
grades	    Điểm của sinh viên trong 1 lớp

### QUAN HỆ TỔNG QUÁT
roles ─┬─< users ─┬─< lecturers ──< classes ──< enrollments >── students
       │          └─< students                     │
       │                                            └─ grades
departments ──< courses ──< classes 