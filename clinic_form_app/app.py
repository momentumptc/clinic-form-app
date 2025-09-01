import streamlit as st
import pandas as pd
from datetime import date

st.title("治療記帳表單")

# 價格設定字典
price_dict = {
    "首次治療 90 分鐘 – 1500": 1500,
    "整合性治療 60 分鐘 – 1800": 1800,
    "整合性治療 60 分鐘 – 套票單堂 1650（10 堂）": 1650,
    "整合性治療 90 分鐘 – 2400": 2400,
    "整合性治療 90 分鐘 – 套票單堂 2200（10 堂）": 2200,
}

# 表單區
with st.form("record_form"):
    日期 = st.date_input("日期", value=date.today())
    姓名 = st.text_input("姓名")
    老師 = st.selectbox("老師", ["陳老師", "林老師", "其他"])
    療程類別 = st.selectbox("療程類別", list(price_dict.keys()))
    金額 = price_dict[療程類別]  # 自動帶入金額
    st.write(f"💰 本次實收金額： **{金額} 元**")
    來源管道 = st.selectbox("來源管道", ["IG 廣告", "FB 廣告", "Google 搜尋", "老客人介紹", "其他"])
    居住地址 = st.text_input("居住地址")
    備註 = st.text_area("備註")

    submitted = st.form_submit_button("送出")

# 儲存紀錄（這裡先存到本地檔案，可改成 Google Sheet）
if submitted:
    new_data = {
        "日期": [日期],
        "姓名": [姓名],
        "老師": [老師],
        "療程類別": [療程類別],
        "實收金額": [金額],
        "來源管道": [來源管道],
        "居住地址": [居住地址],
        "備註": [備註],
    }
    df_new = pd.DataFrame(new_data)
    try:
        old_data = pd.read_excel("records.xlsx")
        df_all = pd.concat([old_data, df_new], ignore_index=True)
    except:
        df_all = df_new
    df_all.to_excel("records.xlsx", index=False)
    st.success("✅ 資料已儲存成功！")
