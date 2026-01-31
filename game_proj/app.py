import random
import streamlit as st

st.set_page_config(page_title="Up-Down 게임", page_icon="🔼")

st.title("🔼🔽 Up-Down 게임")
st.write("1~100 사이의 숫자를 맞혀보세요!")

# -------------------------
# 1) 세션 상태(게임 데이터) 준비
# -------------------------
if "answer" not in st.session_state:
    st.session_state.answer = random.randint(1, 100)
if "tries" not in st.session_state:
    st.session_state.tries = 0
if "history" not in st.session_state:
    st.session_state.history = []  # (입력값, 결과문구)
if "message" not in st.session_state:
    st.session_state.message = "숫자를 입력하고 [확인]을 눌러보세요!"
if "game_over" not in st.session_state:
    st.session_state.game_over = False

# -------------------------
# 2) 사이드바: 게임 리셋
# -------------------------
with st.sidebar:
    st.header("⚙️ 설정")
    if st.button("🔄 새 게임 시작"):
        st.session_state.answer = random.randint(1, 100)
        st.session_state.tries = 0
        st.session_state.history = []
        st.session_state.message = "새 게임이 시작됐어요! 숫자를 입력해보세요."
        st.session_state.game_over = False
        st.rerun()

# -------------------------
# 3) 입력 + 버튼 (핵심 연습)
# -------------------------
col1, col2 = st.columns([2, 1])

with col1:
    guess = st.number_input(
        "내 추측 숫자",
        min_value=1,
        max_value=100,
        step=1,
        disabled=st.session_state.game_over,
    )

with col2:
    check = st.button("✅ 확인", disabled=st.session_state.game_over)

# -------------------------
# 4) 확인 버튼 클릭 시 판정 로직
# -------------------------
if check:
    st.session_state.tries += 1

    if guess < st.session_state.answer:
        st.session_state.message = "🔼 UP! 더 큰 숫자!"
        st.session_state.history.append((guess, "UP"))
    elif guess > st.session_state.answer:
        st.session_state.message = "🔽 DOWN! 더 작은 숫자!"
        st.session_state.history.append((guess, "DOWN"))
    else:
        st.session_state.message = f"🎉 정답! {st.session_state.tries}번 만에 맞혔어요!"
        st.session_state.history.append((guess, "정답"))
        st.session_state.game_over = True

# -------------------------
# 5) 결과/기록 출력
# -------------------------
st.subheader("📣 결과")
st.info(st.session_state.message)

st.subheader("🧾 시도 기록")
if st.session_state.history:
    # 최근 기록이 위로 오게 보여주기
    for i, (g, r) in enumerate(reversed(st.session_state.history), start=1):
        st.write(f"{i}. 입력: **{g}** → **{r}**")
else:
    st.caption("아직 기록이 없어요.")

# -------------------------
# 6) 게임 종료 후 힌트/버튼
# -------------------------
if st.session_state.game_over:
    st.success("게임이 끝났어요! 사이드바에서 [새 게임 시작]을 눌러 다시 할 수 있어요.")
