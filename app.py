import streamlit as st
import random

# 設定網頁標題
st.set_page_config(page_title="1A2B 猜數字遊戲", page_icon="🔢")

def generate_answer(length):
    nums = list("0123456789")
    random.shuffle(nums)
    return "".join(nums[:length])

def check_ab(guess, answer):
    a = sum(1 for g, a in zip(guess, answer) if g == a)
    b = sum(1 for g in guess if g in answer) - a
    return a, b

# 初始化遊戲狀態 (使用 st.session_state 儲存變數)
if 'target' not in st.session_state:
    st.session_state.target = None
if 'history' not in st.session_state:
    st.session_state.history = []

# UI 介面設計
st.title("🔢 1A2B 猜數字網頁版")

# 側邊欄設定
with st.sidebar:
    st.header("遊戲設定")
    length = st.slider("選擇挑戰位數", min_value=3, max_value=6, value=4)
    if st.button("開始新遊戲 / 重置"):
        st.session_state.target = generate_answer(length)
        st.session_state.history = []
        st.rerun()

# 遊戲主體
if st.session_state.target:
    st.info(f"我已經想好了一個 {len(st.session_state.target)} 位數，來猜猜看吧！")
    
    # 建立輸入表單
    with st.form(key='guess_form', clear_on_submit=True):
        user_input = st.text_input(f"請輸入 {len(st.session_state.target)} 個不重複數字")
        submit_button = st.form_submit_button(label='送出答案')

    if submit_button:
        # 防呆檢查
        clean_input = user_input.replace(" ", "")
        if len(clean_input) != len(st.session_state.target) or not clean_input.isdigit():
            st.error(f"❌ 請輸入正確的 {len(st.session_state.target)} 位數字！")
        elif len(set(clean_input)) != len(clean_input):
            st.error("❌ 數字不能重複喔！")
        else:
            # 計算結果並加入歷史紀錄
            a, b = check_ab(clean_input, st.session_state.target)
            st.session_state.history.insert(0, f"猜測: {clean_input} ⮕ 結果: {a}A{b}B")
            
            if a == len(st.session_state.target):
                st.balloons()
                st.success(f"🎊 恭喜猜對了！答案就是 {st.session_state.target}")

    # 顯示歷史紀錄
    if st.session_state.history:
        st.subheader("猜測紀錄")
        for log in st.session_state.history:
            st.write(log)
else:
    st.write("請點擊左側的「開始新遊戲」按鈕來啟動遊戲。")