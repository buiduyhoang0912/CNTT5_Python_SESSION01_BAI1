"""
1. Phân tích lỗi 
- chương trình không bị crash những dữ liệu sai vì code vẫn viết đúng cú pháp của pthon 
chỉ là dữ liệu đnag bị truyền nhầm thôi 
- nguyên nhân gốc là do lỗi logic , ghép nhầm các biến vào các chuỗi text được in ra 
"""
# code 
print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ');
name_patient = input('Nhập tên bệnh nhân: ');
age = int(input('Mời bạn nhập tuổi: '));
symptom = input('Mời bạn nhập triệu chứng bệnh: ');

print(' -- PHIẾU KHÁM BỆNH --- ');
print ('Tên bệnh nhân:', name_patient);
print('Tuổi:', age);
print ('Triệu chứng:', symptom);