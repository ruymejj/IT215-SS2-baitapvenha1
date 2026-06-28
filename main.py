from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]

# @app.get("/getStudents")
@app.get("/students")
def get_students():
    return {"students": students}

# students = get_students()
# print(students)

    """_summary_
        Trace luồng xử lí:
        Client gửi request
        uvicorn nhận request sau đó chuyển request sang fast api
        fast api dò tìm endpoint trong các route đã đăng kí
        thấy đc url đúng thì sẽ gọi và thực thi hàm get_students
        sau đó fast api chuyển thành HTTP response tự đóng gói thành dạng JSON
        sau đó client nhận response
        swagger hiển thị kết quả

        
        Giải thích vì sao FastAPI không nên trả về dạng string thay vì array
        Vì khi chuyển về dạng string sẽ tốn thêm thời gian để có thể cắt chuỗi để lấy dữ liệu là 1 bad practice

        Lỗi thiết kết trong REST endpoint
        trong endpoint không nên có động từ vì HTTP method đã mô tả hành động rồi
        Naming convention nên dùng danh từ số nhiều và chữ thường
    """