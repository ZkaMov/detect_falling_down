# Hướng dẫn chạy Code Python 

Tài liệu này hướng dẫn cách chạy bản code **Phát hiện người ngã & gửi API tới ESP32** từ đầu trên một máy tính mới.

## 1. Yêu cầu hệ thống
- Máy tính phải cài đặt sẵn **Python 3.8** trở lên (Khuyến nghị 3.10 hoặc 3.11).
- Nếu máy tính có GPU NVIDIA, hãy cài đặt CUDA Toolkit phù hợp (tuỳ chọn, để chạy AI mượt hơn).

## 2. Cài đặt các thư viện cần thiết
Mở Terminal / Command Prompt tại thư mục chứa source code (thư mục chứa file `main.py`) và chạy lệnh sau để cài đặt các thư viện lõi:

```bash
pip install numpy opencv-python requests scipy
```

Tiếp theo, cài đặt thư viện PyTorch để chạy model AI (bạn có thể thay đổi link cài theo cấu hình máy tại [trang chủ PyTorch](https://pytorch.org/get-started/locally/)):
```bash
pip install torch torchvision torchaudio
```

*(Lưu ý: Nếu máy không có Card màn hình rời NVIDIA, việc chạy AI có thể sẽ hơi chậm vì nó dùng CPU).*

## 3. Cấu hình IP ESP32 trong Code Python
Khi team IoT mang code này qua môi trường mạng nội bộ mới để test, IP của ESP32 sẽ thay đổi (chứ không còn là `10.210.31.248`).
- **Bước 1:** Bật ESP32, xem Serial Monitor để lấy **Địa chỉ IP mới** của ESP32.
- **Bước 2:** Mở file `main.py` bằng Notepad, VSCode hoặc bất kỳ trình soạn thảo nào.
- **Bước 3:** Tìm đến **Dòng 182** đoạn gọi hàm:
  ```python
  check_esp32_status("10.210.31.248", track_id, esp32_responses)
  ```
  Thay chữ `"10.210.31.248"` thành địa chỉ IP mới của ESP32 vừa xem được. Sau đó lưu lại file (Ctrl+S).

## 4. Chạy chương trình
Cắm Camera USB vào máy tính, hoặc dùng Webcam mặc định của Laptop.
Mở Terminal / Command Prompt tại thư mục dự án và gõ lệnh sau:

```bash
python main.py -C 0
```
*(Số `0` là ID của Camera mặc định. Nếu máy có nhiều Camera, thay đổi số 0 thành 1, 2...)*

## 5. Kịch bản Test logic gọi API ESP32
1. Một người xuất hiện trước camera và ngã / nằm xuống đất.
2. Từ **0 -> 30 giây**: Trạng thái hiển thị là `Lying Down`.
3. Từ **30 -> 40 giây**: Trạng thái đổi sang `Call Check` màu cam.
   - *Trong giai đoạn này, Python tự động bắn API `http://<IP_ESP>/status` để lấy câu trả lời*.
   - Code C++ trên ESP32 cần xử lý đường dẫn `/status` này và trả về text dạng `"safe"` (an toàn), `"danger"` (cấp cứu), hoặc `"pending"` (chưa có phản hồi).
4. Nếu ESP32 trả về `"safe"`: Python lập tức chuyển chữ thành `Laying Down` (an toàn tuyệt đối, tắt báo động).
5. Nếu ESP32 trả về `"danger"` hoặc hết 40 giây mà vẫn chưa safe: Python chuyển sang cảnh báo đỏ `Human in Danger.`

