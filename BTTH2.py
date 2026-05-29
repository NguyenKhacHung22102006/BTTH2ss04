total_revenue = 0
count = 0
for i in range(1,8):
    print(f"Nhập doanh thu ngày {i}:")
    revenue = int(input())
    total_revenue += revenue
    average_revenue = total_revenue / 7
    if revenue >= 5000000:
        count +=1
print("Tổng doanh thu trong 7 ngày là:", total_revenue)
print("Doanh thu trung bình mỗi ngày trong tuần là:", round(average_revenue))
print("số ngày doanh thu trên 5tr đồng là:", count)

