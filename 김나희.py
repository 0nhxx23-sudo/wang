import streamlit as st

# 페이지 레이아웃 설정
st.set_page_config(layout="wide")
st.title("모임 회비 관리 계산기")

# 세션 상태에 슬라이더 값과 제출 상태 저장
if 'tip_val' not in st.session_state:
    st.session_state.tip_val = 10
if 'submitted' not in st.session_state:
    st.session_state.submitted = False

# 메인 레이아웃 분할
col1, col2 = st.columns(2)

with col1:
    # 입력 필드
    total_amount = st.number_input("총 금액 (원)", min_value=0, value=100000)
    num_people = st.number_input("인원 수 (명)", min_value=1, value=4)

    # 슬라이더와 숫자+초기화 버튼 배치
    tip_col_l, tip_col_r = st.columns([8, 2])
    with tip_col_l:
        # 슬라이더의 현재 값을 세션 상태와 동기화
        tip_percent = st.slider("팁/서비스 비율 (%)", 0, 20, key="tip_val")
    with tip_col_r:
        st.write("")  # 라벨 높이 맞춤용
        # 버튼 내부에 현재 숫자와 화살표 표시
        if st.button(f"{st.session_state.tip_val}  ↻", use_container_width=True):
            st.session_state.tip_val = 10
            st.rerun()

    # 하단 실행 버튼
    btn_l, btn_r = st.columns(2)
    with btn_l:
        if st.button("Clear", use_container_width=True):
            st.session_state.submitted = False
            st.session_state.tip_val = 10
            st.rerun()
    with btn_r:
        # 이미지의 주황색 느낌을 주기 위해 primary 타입 사용
        if st.button("Submit", type="primary", use_container_width=True):
            st.session_state.submitted = True

with col2:
    # 결과 표시 필드 (입력 전/후 구분)
    if st.session_state.submitted:
        total_with_tip = total_amount * (1 + tip_percent / 100)
        per_person = total_with_tip / num_people

        st.text_input("1인당 금액 (원)", value=f"{int(per_person):,}", disabled=True)
        st.text_input("팁 포함 총 금액 (원)", value=f"{int(total_with_tip):,}", disabled=True)
    else:
        st.text_input("1인당 금액 (원)", value="", disabled=True)
        st.text_input("팁 포함 총 금액 (원)", value="", disabled=True)