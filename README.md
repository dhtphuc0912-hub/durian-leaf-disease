# Hệ thống chẩn đoán bệnh trên lá sầu riêng

Ứng dụng web chẩn đoán bệnh trên lá cây sầu riêng từ ảnh. Người dùng tải ảnh lá lên hoặc chụp bằng camera, mô hình học sâu (PyTorch) dự đoán loại bệnh, sau đó hệ thống hiển thị thông tin bệnh và các biện pháp xử lý. Đồ án chuyên ngành, Trường Cao đẳng Kỹ thuật Cao Thắng.

## Chức năng

- Đăng ký, đăng nhập, phân quyền người dùng và quản trị viên
- Chẩn đoán bệnh từ ảnh tải lên hoặc chụp trực tiếp bằng camera
- Lưu lịch sử chẩn đoán của từng người dùng
- Tra cứu danh sách bệnh và biện pháp xử lý
- Trang quản trị: quản lý người dùng, bệnh, biện pháp điều trị, mô hình AI
- Thống kê và dashboard

## Công nghệ

| Thành phần | Chi tiết |
| ---------- | -------- |
| Backend | FastAPI (Python), chạy bằng Uvicorn |
| Cơ sở dữ liệu | Microsoft SQL Server, truy cập bằng SQLAlchemy |
| Mô hình AI | PyTorch (hỗ trợ ResNet, EfficientNet, VGG) |
| Giao diện | HTML, CSS, JavaScript (Jinja2 templates) |
| Đóng gói | Docker, Docker Compose |

## Cấu trúc thư mục

```
durian-leaf-disease/
├── app/
│   ├── ai_model.py          Nạp mô hình và dự đoán
│   ├── database.py          Kết nối SQL Server
│   └── models.py            Các bảng (SQLAlchemy)
├── saved_models/            Trọng số mô hình (.pth) và class_names.json
├── static/                  CSS, JavaScript, biểu tượng
│   └── uploads/             Ảnh người dùng tải lên (không đưa lên Git)
├── templates/               Giao diện HTML
├── csdl.sql                 Script tạo CSDL SauRieng
├── main.py                  Điểm khởi chạy FastAPI
├── requirements.txt         Thư viện cần cài
├── Dockerfile
└── docker-compose.yml
```

## Cài đặt và chạy

**Yêu cầu:** Windows, Python 3, SQL Server (Express) và SQL Server Management Studio (SSMS).

### 1. Tạo cơ sở dữ liệu

Mở SSMS, kết nối vào SQL Server của bạn, mở file `csdl.sql` rồi bấm Execute. Script tạo CSDL `SauRieng` cùng dữ liệu mẫu.

### 2. Cấu hình kết nối

Mở `app/database.py` và sửa cho khớp với máy của bạn:

```python
SERVER_NAME = r".\SQLEXPRESS"   # hoặc "localhost", hoặc r".\SQLEXPRESS01"
DATABASE_NAME = "SauRieng"
```

### 3. Cài thư viện

```powershell
git clone https://github.com/dhtphuc0912-hub/durian-leaf-disease.git
cd durian-leaf-disease
python -m venv venv
venv\Scripts\activate
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
```

### 4. Chạy ứng dụng

```powershell
uvicorn main:app --reload
```

Truy cập http://127.0.0.1:8000

## Trọng số mô hình

Thư mục `saved_models/` kèm sẵn `durian_resnet18.pth` và `class_names.json` (danh sách tên lớp bệnh theo đúng thứ tự đầu ra của mô hình). Khi khởi động lần đầu, nếu CSDL chưa có mô hình nào, ứng dụng tự tìm một file trọng số hợp lệ trong thư mục này (ưu tiên EfficientNet-B2, rồi ResNet18, rồi VGG16) và đăng ký làm mô hình đang kích hoạt.

Quản trị viên có thể tải thêm mô hình `.pth` / `.pt` và chọn mô hình kích hoạt ở trang **Mô hình**. Tên lớp trong `class_names.json` phải khớp với cột `class_key` của bảng bệnh trong CSDL, nếu không ứng dụng sẽ không nạp được mô hình.

Có thể đổi thư mục lưu mô hình bằng biến môi trường `DURIAN_MODEL_STORAGE_DIR`, và giới hạn dung lượng tải lên bằng `MAX_MODEL_UPLOAD_BYTES` (mặc định 1 GB).

## Tài khoản demo

| Email | Mật khẩu | Vai trò |
| ----- | -------- | ------- |
| `user@example.com` | `Demo@123` | Người dùng |
| `admin@example.com` | `Demo@123` | Quản trị viên |

Đây chỉ là tài khoản dùng thử trong dữ liệu mẫu, không dùng cho môi trường thật.

## Hạn chế và hướng phát triển

- Chuỗi kết nối SQL Server đang nằm trong mã nguồn, nên chuyển sang biến môi trường hoặc file `.env`
- Mô hình chỉ nhận diện các lớp bệnh có trong dữ liệu huấn luyện, ảnh chụp ngoài vườn với nền phức tạp có thể cho kết quả kém hơn
- Chưa có kiểm thử tự động

## Tác giả

Đồ án chuyên ngành, Trường Cao đẳng Kỹ thuật Cao Thắng, ngành Công nghệ phần mềm.