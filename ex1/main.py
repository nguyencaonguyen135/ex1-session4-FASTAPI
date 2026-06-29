from fastapi import FastAPI, HTTPException

app = FastAPI(title="Product API Management")

# Dữ liệu mẫu
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

# ĐÃ SỬA: Thêm cặp dấu {} vào tham số trên đường dẫn đường truyền
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    # Nếu không tìm thấy, trả về lỗi 404 kèm thông báo rõ ràng
    raise HTTPException(status_code=404, detail="Không tìm thấy sản phẩm")