# Chẩn đoán bệnh trên cây sầu riêng bằng AI

Ứng dụng web cho phép tải ảnh lá sầu riêng lên (hoặc chụp trực tiếp bằng camera) để mô hình học sâu dự đoán bệnh, hiển thị **tối đa 3 bệnh có khả năng cao nhất** kèm độ tin cậy, triệu chứng và biện pháp xử lý. Hệ thống lưu lại lịch sử chẩn đoán và có trang quản trị để quản lý người dùng, danh mục bệnh, biện pháp xử lý và phiên bản mô hình.

Đây là đồ án môn học (đồ án nhóm). Dự án chỉ mang tính hỗ trợ tham khảo, không thay thế ý kiến của chuyên gia nông nghiệp.

## Ảnh chụp màn hình

**Người dùng – chẩn đoán bệnh**

![Trang chẩn đoán](docs/screenshots/user-chuandoan.png)

**Quản trị viên – trang tổng quan, quản lý bệnh, quản lý mô hình**

![Trang tổng quan quản trị](docs/screenshots/admin-index.png)
![Quản lý bệnh](docs/screenshots/admin-benh.png)
![Quản lý phiên bản mô hình](docs/screenshots/admin-model.png)

## Tính năng

**Người dùng**
- Đăng ký, đăng nhập, cập nhật thông tin cá nhân.
- Chẩn đoán bệnh qua ảnh tải lên hoặc chụp từ camera.
- Xem top 3 bệnh dự đoán, độ tin cậy, triệu chứng và biện pháp xử lý; hệ thống đánh dấu kết quả "chưa chắc chắn" khi độ tin cậy cao nhất dưới 0,50.
- Xem lại và xóa lịch sử chẩn đoán, gửi phản hồi về kết quả.
- Tra cứu danh sách bệnh.

**Quản trị viên**
- Quản lý người dùng (tạo, sửa, khóa/mở khóa tài khoản, phân quyền).
- Quản lý danh mục bệnh và biện pháp xử lý.
- Quản lý phiên bản mô hình AI: thêm, sửa thông tin, chọn phiên bản đang dùng để chẩn đoán.
- Xem thống kê.

## Công nghệ

| Thành phần | Công nghệ |
|---|---|
| Backend | Python, FastAPI, Uvicorn, SQLAlchemy |
| Cơ sở dữ liệu | Microsoft SQL Server (kết nối bằng `pyodbc`, ODBC Driver 17) |
| Xác thực | HTTP Basic, mật khẩu băm bằng bcrypt (`passlib`) |
| AI | PyTorch, torchvision (ResNet18, EfficientNet-B2, VGG16 – Transfer Learning) |
| Frontend | HTML, CSS, JavaScript thuần (Jinja2 templates) |

Phiên bản thư viện cụ thể nằm trong `requirements.txt`.

## Cấu trúc thư mục

```
.
├── main.py              # FastAPI: giao diện, API xác thực, chẩn đoán, quản trị
├── app/
│   ├── ai_model.py      # nạp mô hình, tiền xử lý ảnh, dự đoán top 3
│   ├── database.py      # kết nối SQL Server (đọc cấu hình từ biến môi trường)
│   └── models.py        # các bảng SQLAlchemy
├── saved_models/        # trọng số mô hình và class_names.json
├── static/              # CSS, JavaScript, ảnh người dùng tải lên (static/uploads)
├── templates/           # các trang HTML
├── csdl.sql             # script tạo cơ sở dữ liệu và dữ liệu mẫu
└── requirements.txt
```

## Cài đặt và chạy

### 1. Yêu cầu

- Python 3.11 (đã chạy thử với 3.11.9; các phiên bản Python cao hơn chưa được kiểm tra nên có thể không tương thích với các thư viện được ghim phiên bản).
- Microsoft SQL Server (bản Express là đủ) và SQL Server Management Studio.
- [ODBC Driver 17 for SQL Server](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).

### 2. Tạo cơ sở dữ liệu

Mở `csdl.sql` trong SSMS và chạy toàn bộ. Script tạo database `SauRieng`, các bảng, danh mục bệnh mẫu và hai tài khoản demo.

> Lưu ý: nếu database `SauRieng` đã tồn tại, hãy đọc phần cảnh báo ở đầu file `csdl.sql` trước khi chạy.

### 3. Cài thư viện

```powershell
git clone https://github.com/dhtphuc0912-hub/durian-leaf-disease.git
cd durian-leaf-disease
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 4. Cấu hình kết nối cơ sở dữ liệu

Cấu hình đọc từ biến môi trường, không lưu trong mã nguồn:

| Biến | Ý nghĩa | Mặc định |
|---|---|---|
| `DB_SERVER` | Tên máy chủ SQL Server | `.\SQLEXPRESS01` |
| `DB_NAME` | Tên database | `SauRieng` |
| `DB_USER` | Tài khoản SQL Server | (để trống: dùng Windows Authentication) |
| `DB_PASSWORD` | Mật khẩu SQL Server | (trống) |

Ví dụ trong PowerShell:

```powershell
$env:DB_SERVER   = ".\SQLEXPRESS"
$env:DB_USER     = "sa"
$env:DB_PASSWORD = "mat-khau-cua-ban"
```

### 5. Chạy ứng dụng

```powershell
uvicorn main:app --reload
```

Mở trình duyệt tại `http://127.0.0.1:8000`.

## Tài khoản demo

Chỉ dùng để thử nghiệm.

| Email | Mật khẩu | Vai trò |
|---|---|---|
| `user@example.com` | `Demo@123` | Người dùng |
| `admin@example.com` | `Demo@123` | Quản trị viên |

## Mô hình AI

Bài toán phân loại ảnh đa lớp gồm **16 lớp** (15 lớp bệnh và 1 lớp lá khỏe mạnh). Ba kiến trúc ResNet18, EfficientNet-B2 và VGG16 được huấn luyện bằng Transfer Learning (trọng số ImageNet) và so sánh trên cùng một tập Test.

### Kết quả

Dữ liệu chia phân tầng theo tỷ lệ 70% Train, 15% Validation, 15% Test.

| Mô hình | Test accuracy | Weighted F1 |
|---|---|---|
| ResNet18 | 96,10% | 96,09% |
| EfficientNet-B2 | **96,66%** | **96,65%** |
| VGG16 | 94,40% | 94,38% |

Các chỉ số đo trên tập kiểm thử của dữ liệu tổng hợp từ các bộ ảnh công khai, nên chưa chắc phản ánh đầy đủ chất lượng khi dùng ảnh chụp ngoài vườn trong điều kiện khác.

### Trọng số kèm trong repo

Repo kèm trọng số ResNet18 (`saved_models/durian_resnet18.pth`) và danh sách lớp (`class_names.json`) để chạy thử ngay. Trọng số EfficientNet-B2 và VGG16 không đi kèm repo (VGG16 hơn 500 MB, vượt giới hạn của GitHub). Muốn dùng mô hình khác, đặt tệp `.pth` vào `saved_models/` rồi thêm phiên bản tại trang quản lý mô hình của quản trị viên.

### Quy trình huấn luyện

- Tổng hợp dữ liệu từ ba nguồn công khai, chuẩn hóa nhãn, loại ảnh trùng lặp.
- Tiền xử lý: chuẩn hóa hướng ảnh theo EXIF, đưa về 224×224, chuẩn hóa theo thông số ImageNet.
- Tăng cường dữ liệu cho tập huấn luyện: cắt ngẫu nhiên, lật ngang, xoay ±15°, thay đổi nhẹ độ sáng, tương phản và màu sắc.
- Thay lớp phân loại cuối bằng 16 lớp, tinh chỉnh toàn bộ mạng. Hàm mất mát CrossEntropyLoss, tối ưu SGD (lr 0,01, momentum 0,9), giảm learning rate khi `val_loss` không cải thiện, dừng sớm và lưu trọng số tốt nhất.
- Đánh giá bằng Accuracy, weighted F1, ma trận nhầm lẫn và accuracy theo từng nguồn dữ liệu.

## Dữ liệu huấn luyện

Dữ liệu không được đưa lên repo. Ba nguồn công khai được sử dụng:

- T. Nguyen (2025), *Image Dataset of Ten Durian Diseases Captured in Real-Field Conditions from a Family Orchard in Vinh Long, Vietnam*, Mendeley Data, DOI: [10.17632/mhjwyb5p48.1](https://doi.org/10.17632/mhjwyb5p48.1).
- N. T. Truong, N. X. Linh, C. P. D. Thang, L. Tuong, *A Durian Leaf Image Dataset of Common Diseases in Vietnam for Agricultural Diagnosis*, Mendeley Data, DOI: [10.17632/pxzvksbwnj.5](https://doi.org/10.17632/pxzvksbwnj.5).
- cthng123, [*Durian Leaf Disease Dataset*](https://www.kaggle.com/datasets/cthng123/durian-leaf-disease-dataset), Kaggle.

Giấy phép sử dụng của từng bộ dữ liệu xem tại trang của bộ dữ liệu đó.

## Hạn chế

- Xác thực dùng HTTP Basic, thông tin đăng nhập được gửi trong mỗi request. Khi triển khai thật cần chạy qua HTTPS và nên chuyển sang cơ chế phiên hoặc token.
- Dữ liệu huấn luyện tổng hợp từ các bộ ảnh có sẵn, mức độ đa dạng về ánh sáng, bối cảnh và điều kiện canh tác còn hạn chế, nên mô hình có thể kém chính xác hơn trên ảnh chụp thực tế ở vườn khác.
- Hệ thống chẩn đoán từ một ảnh duy nhất; một cây có thể có triệu chứng ở nhiều bộ phận. Ngưỡng 0,50 chỉ là cách đơn giản để nhận biết kết quả chưa chắc chắn.
- Mô hình chỉ nhận diện các nhóm bệnh đã huấn luyện; ảnh không phải lá sầu riêng hoặc bệnh ngoài danh mục vẫn có thể bị gán vào một lớp gần nhất.
- Hiện chỉ hỗ trợ SQL Server và chưa có bộ kiểm thử tự động.
- Mật khẩu tài khoản demo chỉ để thử, cần đổi trước khi triển khai.

## Tài liệu tham khảo

- costalferz, [*Leaf-Disease-Classification-Augment*](https://github.com/costalferz/Leaf-Disease-Classification-Augment), GitHub.
- Các bộ dữ liệu Mendeley Data và Kaggle nêu ở mục Dữ liệu huấn luyện.

## Thành viên

Đồ án nhóm. Phần việc của tôi: (Dựng app và train model).
