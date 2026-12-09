HƯỚNG DẪN CÀI ĐẶT VÀ CHẠY CHƯƠNG TRÌNH CA
1. Cài Python
Vào https://www.python.org/downloads/ để tải Python và cài đặt. Khi cài, nhớ tích chọn “Add Python to PATH”, sau đó chọn Install Now.
Mở CMD hoặc Terminal và kiểm tra:
python --version
Nếu lệnh trên không chạy, thử:
py --version
2. Cài VS Code
Tải VS Code tại https://code.visualstudio.com/ và cài đặt như phần mềm bình thường.
Mở VS Code → Extensions (Ctrl + Shift + X) → tìm “Python” của Microsoft → chọn Install.
3. Tải và mở code
Trên GitHub, mở repository của project → chọn Code → Download ZIP. Giải nén file vừa tải.
Trong VS Code, chọn File → Open Folder… → chọn thư mục pythonCA vừa giải nén.
Trong thư mục cần có ít nhất hai file chính:
•	ca.py – file chạy thuật toán CA.
•	data.py – file chứa dữ liệu tọa độ cửa hàng.
Nếu VS Code yêu cầu chọn Python, nhấn Ctrl + Shift + P → tìm “Python: Select Interpreter” → chọn phiên bản Python đã cài.
4. Cài thư viện
Trong VS Code, chọn Terminal → New Terminal rồi chạy lệnh:
python -m pip install numpy matplotlib
Nếu máy dùng lệnh py, chạy:
py -m pip install numpy matplotlib
5. Chạy chương trình
Mở Terminal : Ctrl + ~ , sẽ hiện ra cửa số Terminal bên dưới 
Trong Terminal, đảm bảo đường dẫn đang ở thư mục có file ca.py. Nhập:
python ca.py
Hoặc:
py ca.py
Có thể chạy bằng cách mở ca.py rồi nhấn nút Run Python File ở góc trên bên phải VS Code.
6. Xem kết quả
Chương trình chạy 30 lần và hiển thị kết quả trong Terminal. Khi chạy xong, các file kết quả được tạo hoặc cập nhật:
•	ca_results.txt – kết quả các lần chạy và thống kê.
•	ca_convergence.png – biểu đồ quá trình hội tụ.
•	ca_warehouse.png – hình vị trí kho hàng và các cửa hàng.
7. Nếu gặp lỗi
Lỗi	Cách xử lý
No module named 'numpy'	Chạy: python -m pip install numpy
No module named 'matplotlib'	Chạy: python -m pip install matplotlib
Không tìm thấy data.py	Đảm bảo ca.py và data.py nằm cùng thư mục rồi chạy lại.
Lưu ý: Nếu đã cài thư viện nhưng vẫn báo thiếu, hãy kiểm tra VS Code đang chọn đúng Python Interpreter hay chưa.
