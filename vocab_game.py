import time
import streamlit as st

st.title("⏱️ เกมเติมศัพท์จับเวลา")

QUESTIONS = [
    ("ข้อ 1: An `a _ _ l e` a day keeps the doctor away. 🍎", "apple"),
    ("ข้อ 2: Cats love to eat `f _ s h`. 🐟", "fish"),
    ("ข้อ 3: The king of the jungle is a `t _ g e r`. 🐯", "tiger"),
    ("ข้อ 4: The largest land animal is an `e l e p h _ n t`. 🐘", "elephant"),
    ("ข้อ 5: The color of a sunset orange fruit is `o r _ n g e`. 🍊", "orange"),
    ("ข้อ 6: You ride a `b i c y c l _` on two wheels. 🚲", "bicycle"),
    ("ข้อ 7: Use an `u m b r e l l _` when it rains. ☔", "umbrella"),
    ("ข้อ 8: An `a i r p l _ n _` flies in the sky. ✈️", "airplane"),
    ("ข้อ 9: A `d o c t o r` helps sick people. 🩺", "doctor"),
    ("ข้อ 10: A `t e a c h _ r` works at school. 🧑‍🏫", "teacher"),
]


# กำหนดค่าเริ่มต้นใน session_state
if "answers" not in st.session_state:
    st.session_state.answers = [""] * len(QUESTIONS)


# ฟังก์ชันเคลียร์ค่าทุกข้อเมื่อกดปุ่มเริ่มใหม่

def reset_game():
    st.session_state.answers = [""] * len(QUESTIONS)
    st.session_state.start = time.time()
    st.session_state.is_ended = False


@st.dialog("📊 สรุปผลการเล่นเกม")
def show_result_dialog(answers):
    st.balloons()
    score = 0

    for index, ((_, correct_answer), answer) in enumerate(zip(QUESTIONS, answers), start=1):
        if answer.strip().lower() == correct_answer:
            st.success(f"✅ ข้อ {index}: ถูกต้อง")
            score += 1
        else:
            st.error(f"❌ ข้อ {index}: ยังไม่ถูกต้อง (คำตอบ: '{answer.strip().lower()}')")

    st.info(f"🏆 ได้คะแนนรวม: {score} จาก {len(QUESTIONS)} คะแนน")

    if score == len(QUESTIONS):
        st.success("🎉 You win!")
    else:
        st.error("💀 You lose!")


st.button("🎮 เริ่มเล่นเกม", on_click=reset_game)

if "start" in st.session_state and not st.session_state.get("is_ended", False):
    time_left = int(30 - (time.time() - st.session_state.start))

    if time_left > 0:
        st.error(f"⏳ เหลือเวลา: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.rerun()

st.divider()

# ช่องรับคำตอบทั้งหมด 10 ข้อ
for index, (question, _) in enumerate(QUESTIONS):
    st.session_state.answers[index] = st.text_input(
        question,
        value=st.session_state.answers[index],
        key=f"answer_{index}",
    )

if "start" in st.session_state and not st.session_state.get("is_ended", False):
    if st.button("📥 ส่งคำตอบ"):
        st.session_state.is_ended = True
        st.rerun()

    time.sleep(1)
    st.rerun()

if st.session_state.get("is_ended", False):
    show_result_dialog(st.session_state.answers)

st.divider()
st.write("นางสาวดีใจ ยิ้มแย้ม เลขที่ 5 ม.4/5")
