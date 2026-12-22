!pip install streamlit

# Commented out IPython magic to ensure Python compatibility.
# %%writefile 017.py
# import streamlit as st
# 
# #ตั้งค่าเว็บไซต์
# st.set_page_config(
#     page_title="JANRY PET TOWN",
#     page_icon="♡🐾"
# )
# 
# #กำหนดราคา
# prices = {
#     "บริการอาบน้ำ":250,
#     "บริการอาบน้ำและตัดขนสัตว์":300,
#     "บริการฝากเลี้ยง":400
# }
# 
# #แสดงหัวข้อเว็บไซต์
# st.title("♡🐾JANRY PET TOWN")
# st.write("ระบบบริการเลี้ยงดูสัตว์เลี้ยง")
# 
# st.divider()
# 
# #แสดงประเภทตั๋ว
# st.subheader("ประเภทบริการ")
# col1, col2, col3 = st.columns(3)
# with col1:
#   st.info("บริการอาบน้ำ")
#   st.write("250 บาท")
# 
# with col2:
#   st.info("บริการอาบน้ำและตัดขนสัตว์")
#   st.write("300 บาท")
# 
# with col3:
#   st.info("บริการฝากเลี้ยง")
#   st.write("400 บาท/วัน")
# 
# st.divider()
# 
# #แบบฟอร์มสั่งซื้อ
# st.subheader("แบบฟอร์มการจองคิวรับบริการ")
# name = st.text_input("ชื่อผู้ซื้อ")
# ticket = st.selectbox(
#     "เลือกประเภทบริการ",
#     ["บริการอาบน้ำ","บริการอาบน้ำและตัดขน","บริการฝากเลี้ยง"]
# )
# quantity = st.number_input(
#     "จำนวนคิวที่รับบริการต่อวัน",
#     min_value =1,
#     max_value =10,
#     value =1
# )
# 
# #คำนวณราคาตั๋ว
# price = prices[ticket]
# total = price * quantity
# 
# st.write("ราคาของแต่ละบริการ: ",price,"บาท")
# st.write("จำนวน: ",quantity,"บริการ")
# st.subheader(f"ยอดรวม{total:,}บาท")
# st.divider()
# #การยืนยันคำสั่งซื้อ
# if st.button("ยืนยันการสั่งซื้อ"):
#   if name == " ":
#     st.error("กรุณากรอกชื่อผู้ซื้อ")
#   else:
#     st.success("จองบริการเรียบร้อยแล้ว🐶ྀི!")
# 
#     st.subheader("สรุปคำสั่งซื้อ")
# 
#     st.write("ชื่อผู้ซื้อ:",name)
#     st.write("ประเภทบริการ:",ticket)
#     st.write("จำนวน:",quantity,"บริการ")
#     st.write("ราคาของแต่ละบริการ:",price,"บาท")
# 
#     st.success(f"ยอดชำระ{total:,}บาท")
# st.caption("♡🐾JANRY PET TOWN")

from google.colab import files
files.download("app.py")
