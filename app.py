import streamlit as st
from streamlit_ace import st_ace
import random
import difflib
from datetime import datetime

st.set_page_config(page_title="Python 명령어 타자연습", page_icon="⌨️", layout="wide")

CODE_BANK = {
    "초급": [
        'print("Hello Python")',
        'name = input("이름: ")',
        'age = int(input("나이: "))',
        'score = 90',
        'print(type(score))',
        'a = 10\nb = 20\nprint(a + b)',
        'for i in range(5):\n    print(i)',
    ],
    "중급": [
        'scores = [80, 90, 100]\nprint(sum(scores))',
        'for i in range(1, 11):\n    if i % 2 == 0:\n        print(i)',
        'def hello(name):\n    print(name + "님 안녕하세요")\n\nhello("민수")',
        'fruits = ["apple", "banana", "grape"]\nfor fruit in fruits:\n    print(fruit)',
        'num = int(input("숫자: "))\nif num > 0:\n    print("양수")\nelse:\n    print("0 또는 음수")',
    ],
    "고급": [
        'students = {"민수": 90, "지아": 85, "하준": 95}\nfor name, score in students.items():\n    print(name, score)',
        'def average(numbers):\n    total = sum(numbers)\n    return total / len(numbers)\n\nprint(average([80, 90, 100]))',
        'numbers = [1, 2, 3, 4, 5]\neven_numbers = [n for n in numbers if n % 2 == 0]\nprint(even_numbers)',
        'try:\n    age = int(input("나이: "))\n    print(age)\nexcept ValueError:\n    print("숫자를 입력하세요")',
        'with open("data.txt", "w", encoding="utf-8") as f:\n    f.write("Python typing practice")',
    ]
}

if "level" not in st.session_state:
    st.session_state.level = "초급"

if "target_code" not in st.session_state:
    st.session_state.target_code = random.choice(CODE_BANK["초급"])

if "start_time" not in st.session_state:
    st.session_state.start_time = datetime.now()

st.title("⌨️ Python 명령어 타자연습")
st.write("난이도를 선택하고 제시된 Python 명령어를 코드 입력창에 똑같이 입력하세요.")

student_name = st.text_input("학생 이름")

level = st.radio(
    "난이도 선택",
    ["초급", "중급", "고급"],
    horizontal=True
)

if level != st.session_state.level:
    st.session_state.level = level
    st.session_state.target_code = random.choice(CODE_BANK[level])
    st.session_state.start_time = datetime.now()
    st.rerun()

col1, col2 = st.columns(2)

with col1:
    st.subheader(f"제시 코드 - {level}")
    st.code(st.session_state.target_code, language="python")

with col2:
    st.subheader("코드 입력창")
    user_code = st_ace(
        language="python",
        theme="github",
        key=f"editor_{level}_{st.session_state.target_code}",
        height=320,
        font_size=16,
        tab_size=4,
        auto_update=True,
        wrap=True,
        show_gutter=True,
        show_print_margin=False,
        placeholder="여기에 Python 명령어를 입력하세요."
    )

col_btn1, col_btn2 = st.columns(2)

with col_btn1:
    check = st.button("결과 확인", use_container_width=True)

with col_btn2:
    if st.button("새 문제", use_container_width=True):
        st.session_state.target_code = random.choice(CODE_BANK[level])
        st.session_state.start_time = datetime.now()
        st.rerun()

if check:
    target = st.session_state.target_code.strip()
    user = user_code.strip() if user_code else ""

    accuracy = round(difflib.SequenceMatcher(None, target, user).ratio() * 100, 1)

    elapsed = datetime.now() - st.session_state.start_time
    seconds = max(elapsed.total_seconds(), 1)
    speed = round((len(user) / seconds) * 60, 1)

    st.divider()
    st.subheader("📊 연습 결과")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("학생", student_name if student_name else "미입력")
    c2.metric("난이도", level)
    c3.metric("정확도", f"{accuracy}%")
    c4.metric("속도", f"{speed} 글자/분")

    if target == user:
        st.success("완벽합니다. 제시 코드와 정확히 일치합니다.")
    elif accuracy >= 90:
        st.info("거의 정확합니다. 오타나 공백을 확인하세요.")
    elif accuracy >= 70:
        st.warning("들여쓰기, 괄호, 따옴표를 다시 확인하세요.")
    else:
        st.error("제시 코드를 보고 천천히 다시 입력해보세요.")

    st.subheader("차이 비교")
    diff = difflib.ndiff(target.splitlines(), user.splitlines())
    st.code("\n".join(diff), language="text")
