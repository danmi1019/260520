import streamlit as st
from datetime import datetime

# 페이지 기본 설정
st.set_page_config(
    page_title="정동훈의 웹앱",
    page_icon="🚀",
    layout="wide"
)

# CSS 스타일 적용
st.markdown("""
<style>
/* 전체 배경 */
.stApp {
    background: linear-gradient(135deg, #141E30 0%, #243B55 100%);
    color: white;
}

/* 제목 스타일 */
.main-title {
    font-size: 56px;
    font-weight: 900;
    text-align: center;
    color: #ffffff;
    margin-top: 30px;
    margin-bottom: 10px;
    text-shadow: 0px 0px 20px rgba(0, 255, 255, 0.7);
}

/* 부제목 */
.sub-title {
    font-size: 22px;
    text-align: center;
    color: #dbeafe;
    margin-bottom: 40px;
}

/* 카드 스타일 */
.card {
    background: rgba(255, 255, 255, 0.12);
    padding: 28px;
    border-radius: 22px;
    box-shadow: 0px 8px 30px rgba(0, 0, 0, 0.35);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.25);
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0px 12px 40px rgba(0, 255, 255, 0.25);
}

/* 카드 제목 */
.card-title {
    font-size: 26px;
    font-weight: 800;
    color: #67e8f9;
    margin-bottom: 12px;
}

/* 카드 내용 */
.card-text {
    font-size: 17px;
    color: #f8fafc;
    line-height: 1.7;
}

/* 강조 박스 */
.highlight {
    background: linear-gradient(90deg, #06b6d4, #3b82f6);
    padding: 18px;
    border-radius: 16px;
    color: white;
    font-size: 20px;
    text-align: center;
    font-weight: 700;
    box-shadow: 0px 0px 25px rgba(59, 130, 246, 0.5);
}

/* 푸터 */
.footer {
    text-align: center;
    color: #cbd5e1;
    margin-top: 60px;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

# 사이드바
st.sidebar.title("⚙️ 메뉴")
name = st.sidebar.text_input("이름을 입력하세요", "정동훈")
mood = st.sidebar.selectbox(
    "오늘의 기분은?",
    ["😃 최고예요", "🔥 열정 넘쳐요", "😎 자신 있어요", "🤔 집중 모드"]
)

st.sidebar.markdown("---")
st.sidebar.write("현재 시간")
st.sidebar.success(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

# 메인 타이틀
st.markdown("<div class='main-title'>🚀 정동훈의 웹앱</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='sub-title'>Streamlit으로 만든 감성 넘치는 나만의 멋진 웹페이지</div>",
    unsafe_allow_html=True
)

# 환영 메시지
st.markdown(
    f"<div class='highlight'>안녕하세요, {name}님! 오늘도 멋진 하루입니다 {mood}</div>",
    unsafe_allow_html=True
)

st.write("")

# 3개 컬럼 카드
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
        <div class="card-title">💡 나의 소개</div>
        <div class="card-text">
        안녕하세요!<br>
        저는 Streamlit으로 웹앱을 만들고 있습니다.<br>
        간단한 코드로도 멋진 웹페이지를 만들 수 있어요.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <div class="card-title">🎯 목표</div>
        <div class="card-text">
        프로그래밍 실력을 키우고,<br>
        나만의 프로젝트를 완성하는 것이 목표입니다.<br>
        꾸준히 배우면 누구나 만들 수 있습니다.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <div class="card-title">🔥 오늘의 한마디</div>
        <div class="card-text">
        작은 코드 한 줄이<br>
        멋진 프로그램의 시작입니다.<br>
        오늘도 한 단계 성장해 봅시다!
        </div>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# 인터랙션 영역
st.subheader("✨ 나만의 메시지 만들기")

message = st.text_input("화면에 띄울 문구를 입력하세요", "나는 오늘도 성장 중이다!")

if st.button("멋지게 출력하기"):
    st.balloons()
    st.success(f"🌟 {message}")

# 진행률 표현
st.write("")
st.subheader("📈 오늘의 성장 게이지")

progress = st.slider("오늘의 공부 집중도는 몇 %인가요?", 0, 100, 80)
st.progress(progress)

if progress >= 80:
    st.info("대단해요! 오늘 집중력이 아주 좋습니다 🔥")
elif progress >= 50:
    st.warning("괜찮아요! 조금만 더 집중하면 더 좋아질 수 있어요 💪")
else:
    st.error("잠깐 쉬었다가 다시 시작해 봅시다 🌱")

# 이미지 느낌의 이모지 배너
st.write("")
st.markdown("""
<div class="card">
    <div class="card-title">🌌 Welcome to My Digital Space</div>
    <div class="card-text">
    이 웹앱은 Python과 Streamlit으로 제작되었습니다.<br>
    사이드바, 버튼, 입력창, 슬라이더, 카드 디자인을 활용해
    단순한 페이지를 훨씬 풍부하게 만들 수 있습니다.
    </div>
</div>
""", unsafe_allow_html=True)

# 푸터
st.markdown("""
<div class="footer">
    Made with Python 🐍 & Streamlit 🚀<br>
    © 2026 정동훈의 웹앱
</div>
""", unsafe_allow_html=True)
