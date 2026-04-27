import streamlit as st
import time
import random
import json

# 1. 페이지 설정: 레이아웃 중앙 정렬
st.set_page_config(page_title="메뉴 추천 퀴즈", layout="centered") 

# 2. UI 스타일 조정
st.markdown("""
    <style>
    html, body, [class*="st-"] {
        font-size: 18px;
    }
    h1 {
        font-size: 2.2rem !important;
        padding-bottom: 10px;
        text-align: center;
    }
    h3 {
        font-size: 1.4rem !important;
        color: #444;
        text-align: center;
        margin-bottom: 20px;
    }
    .stForm {
        border-radius: 15px;
        padding: 30px;
        background-color: #f9f9f9;
    }
    div.stButton > button {
        width: 100%;
        height: 3.5em;
        font-size: 1.1rem !important;
        font-weight: bold;
        background-color: #4CAF50;
        color: white;
        border-radius: 10px;
        margin-top: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- [캐싱 기능] ---
@st.cache_data
def load_menu_data():
    time.sleep(1) 
    try:
        with open('menu.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"데이터 없음": [{"name": "파일을 확인해주세요", "spicy": "", "heavy": ""}]}

# 세션 상태 초기화
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

# --- 화면 분기 처리 ---
if not st.session_state.logged_in:
    # [1단계: 로그인 화면]
    st.markdown("<h1>🍴 오늘의 메뉴 선정 퀴즈</h1>", unsafe_allow_html=True)
    st.markdown("<h3>과제 제출자 정보</h3>", unsafe_allow_html=True)
    st.info(" 학번: 2023204060 / 이름: 임민호")
    
    st.divider()

    with st.form("login_form"):
        st.write(" 서비스 이용을 위해 로그인해주세요.")
        input_id = st.text_input("아이디 (학번)", placeholder="학번을 입력하세요")
        input_pw = st.text_input("비밀번호 (이름)", type="password", placeholder="이름을 입력하세요")
        login_btn = st.form_submit_button("로그인")
        
        if login_btn:
            if input_id == "2023204060" and input_pw == "임민호":
                st.session_state.logged_in = True
                st.success(" 로그인 성공! 퀴즈로 이동합니다.")
                time.sleep(1)
                st.rerun()
            else:
                st.error(" 학번 또는 이름이 틀렸습니다.")

else:
    # [2단계: 퀴즈 화면]
    st.markdown("<h1> 오늘의 메뉴 추천 퀴즈</h1>", unsafe_allow_html=True)
    st.sidebar.success(f"임민호님 환영합니다!")
    if st.sidebar.button("로그아웃"):
        st.session_state.logged_in = False
        st.rerun()

    menu_data = load_menu_data()

    st.write("### 몇 가지 질문에 답하면 메뉴를 골라드릴게요!")
    
    q1 = st.radio("1. 지금 가장 땡기는 음식 종류는?", list(menu_data.keys()))
    q2 = st.select_slider("2. 얼마나 맵게 드시고 싶나요?", options=["전혀 안 맵게", "매콤하게", "눈물 나게"])
    q3 = st.radio("3. 현재 배고픈 상태는?", ["가볍게 먹고 싶음", "보통", "매우 배고픔 (폭식 예고)"])

    st.divider()

    
    if st.button("결과 확인하기 (Quiz Result)"):
        with st.spinner('당신의 취향을 분석 중입니다...'):
            time.sleep(1.5)
            
            category_menus = menu_data[q1]
            
            # 취향 필터링
            recommended_list = [
                m['name'] for m in category_menus 
                if m['spicy'] == q2 and m['heavy'] == q3
            ]
            
            if not recommended_list:
                result_menu = random.choice([m['name'] for m in category_menus])
                match_message = "완벽히 일치하는 메뉴는 없지만, 가장 유사한 메뉴를 추천해요!"
            else:
                result_menu = random.choice(recommended_list)
                match_message = f"민호님의 입맛에 딱 맞는 '{q1}' 메뉴를 찾았습니다!"
                
            st.balloons()
            st.markdown(f"""
                <div style="padding:20px; border-radius:15px; background-color:#e1f5fe; text-align:center;">
                    <h2 style="color:#01579b;">오늘의 추천 메뉴: {result_menu}!</h2>
                    <p style="font-size:1.2rem;">{match_message}</p>
                </div>
            """, unsafe_allow_html=True)