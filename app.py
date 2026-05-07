import streamlit as st
from streamlit_ace import st_ace
import random
import difflib
from datetime import datetime

st.set_page_config(
    page_title="Python 코드 타자연습",
    page_icon="⌨️",
    layout="wide"
)

PYTHON_CODES = [
    'print("Hello, Python!")',

    '''score = 75
if score >= 60:
    print("합격입니다")
else:
    print("불합격입니다")''',

    '''for i in range(5):
    print(i)''',

    '''def hello():
    print("안녕하세요")

hello()''',

    '''name = input("이름을 입력하세요: ")
print(name + "님 환영합니다!")''',

    '''numbers = [1, 2, 3, 4, 5]
for n in numbers:
    print(n * 2)''',

    '''total = 0
for i in range(1, 11):
    total += i
print(total)''',

    '''age = int(input("나이: "))
if age >= 20:
    print("성인입니다")
else:
    print("청소년입니다")'''
]

if "target_code" not in st.session_state:
    st.session_state.target_code = random.choice(PYTHON_CODES)

if "start_time" not in st.session_state:
    st.session_state.start_time = datetime.now()

st.title("⌨️ Python 코드 타자연습")
st.write("제시된 Python 코드를 코드 에디터에 똑같이 입력해 보세요.")

student_name = st.text_input("학생 이름을 입력하세요")

col1, col2 = st.columns(2)

with col1:
    st.subheader("제시 코드")
    st.code(st.session_state.target_code, language="python")

with col2:
    st.subheader("입력 코드")
    user_code = st_ace(
        language="python",
        theme="github",
        key="code_editor",
        height=300,
        font_size=16,
        tab_size=4,
        auto_update=True,
        wrap=True,
        placeholder="여기에 Python 코드를 입력하세요."
    )

col_btn1, col_btn2 = st.columns(2)

with col_btn1:
    check = st.button("결과 확인")

with col_btn2:
    if st.button("새 문제"):
        st.session_state.target_code = random.choice(PYTHON_CODES)
        st.session_state.start_time = datetime.now()
        st.rerun()

if check:
    if not student_name:
        st.warning("학생 이름을 입력해주세요.")
    elif not user_code:
        st.warning("코드를 입력해주세요.")
    else:
        target = st.session_state.target_code.strip()
        user = user_code.strip()

        similarity = difflib.SequenceMatcher(None, target, user).ratio()
        accuracy = round(similarity * 100, 1)

        elapsed = datetime.now() - st.session_state.start_time
        seconds = max(elapsed.total_seconds(), 1)

        typed_chars = len(user)
        speed = round((typed_chars / seconds) * 60, 1)

        st.divider()
        st.subheader("📊 결과")

        c1, c2, c3 = st.columns(3)
        c1.metric("학생 이름", student_name)
        c2.metric("정확도", f"{accuracy}%")
        c3.metric("타자 속도", f"{speed} 글자/분")

        if target == user:
            st.success("완벽합니다! 제시 코드와 정확히 일치합니다.")
        elif accuracy >= 90:
            st.info("아주 잘했습니다. 작은 오타만 확인해보세요.")
        elif accuracy >= 70:
            st.warning("대체로 비슷하지만 들여쓰기나 오타를 다시 확인해보세요.")
        else:
            st.error("제시 코드를 다시 보고 천천히 입력해보세요.")

        st.subheader("🔍 차이 비교")
        diff = difflib.ndiff(target.splitlines(), user.splitlines())
        diff_text = "\n".join(diff)
        st.code(diff_text)
