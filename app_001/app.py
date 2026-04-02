import streamlit as st

# 페이지 설정 (넓게 쓰기)
st.set_page_config(page_title="모임 회비 관리 계산기", layout="wide")

# --- CSS: 5번째 사진 디자인 완벽 재현 ---
st.markdown("""
    <style>
    /* 숫자 입력창 +, - 버튼 숨기기 */
    button.step-up, button.step-down { display: none; }
    
    /* Submit 버튼 (주황색) */
    div.stButton > button:first-child {
        background-color: #FF7F27 !important;
        color: white !important;
        border: none !important;
        height: 48px;
        font-weight: bold;
        font-size: 18px;
        border-radius: 8px;
    }
    
    /* 슬라이더 주황색 깔맞춤 */
    div[data-baseweb="slider"] > div > div { background-color: #FF7F27 !important; }
    div[role="slider"] { background-color: #FF7F27 !important; border: 2px solid #FF7F27 !important; }

    /* 결과창 박스 스타일 */
    .result-box {
        background-color: #ffffff;
        padding: 25px;
        border-radius: 12px;
        border: 1px solid #eeeeee;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.05);
    }
    </style>
    """, unsafe_allow_html=True)

st.title("모임 회비 관리 계산기")
st.write("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")
st.write("")

# 레이아웃 나누기
col1, space, col2 = st.columns([1, 0.1, 1])

with col1:
    st.write("### 총 금액 (원)")
    total_bill = st.number_input("total", value=100000, step=1000, key="bill_key", label_visibility="collapsed")
    
    st.write("### 인원 수 (명)")
    people = st.number_input("people", min_value=1, value=4, key="people_key", label_visibility="collapsed")
    
    st.write("### 팁/서비스 비율 (%)")
    tip_percent = st.slider("tip", 0, 20, 10, key="tip_key", label_visibility="collapsed")
    
    # 하단 버튼
    st.write("")
    btn_c1, btn_c2 = st.columns(2)
    with btn_c1:
        if st.button("Clear", use_container_width=True):
            st.rerun()
    with btn_c2:
        st.button("Submit", use_container_width=True)

with col2:
    # 계산
    total_with_tip = total_bill * (1 + tip_percent / 100)
    per_person = total_with_tip / people

    # 결과창 (HTML)
    st.markdown(f"""
    <div class="result-box">
        <p style="color:#888888; font-size:16px;">1인당 금액 (원)</p>
        <h1 style="color:#333333; margin-top:0;">{int(per_person):,}</h1>
        <hr style="border:0.5px solid #eeeeee; margin: 20px 0;">
        <p style="color:#888888; font-size:16px;">팁 포함 총 금액 (원)</p>
        <h1 style="color:#333333; margin-top:0;">{int(total_with_tip):,}</h1>
    </div>
    """, unsafe_allow_html=True)