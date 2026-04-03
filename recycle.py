import streamlit as st

# 網頁標題與設計
st.set_page_config(page_title="Mach 的回收小管家", page_icon="♻️")
st.markdown("<h3 style='text-align: center; color: #4CAF50;'>🚀 Mach 數位工作室作品</h3>", unsafe_allow_html=True)
st.title("♻️ 綠在區區回收小管家")

st.info("💡 呢個程式係由 **Mach** 用最新嘅 **Mac mini M4** 親手編寫而成！")

# 網頁輸入框
name = st.text_input("請問大師點稱呼？", "環保達人")
bottles = st.number_input("今日回收咗幾多個【膠樽】？", min_value=0, step=1)
cans = st.number_input("今日回收咗幾多個【鋁罐】？", min_value=0, step=1)
paper = st.number_input("今日回收咗幾多公斤【廢紙】？", min_value=0.0, step=0.1)

# 計算邏輯
if st.button("即刻計分！"):
    total = (bottles * 10) + (cans * 10) + (paper * 10)
    st.balloons() # 成功時彈出氣球特效！
    st.success(f"報告 {name}：你今日賺咗 {total} 積分！")
    st.caption("© 2026 Crafted with ❤️ by Mach | Powered by Mac mini M4")
