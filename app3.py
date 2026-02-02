import streamlit as st
from datetime import date

# アプリの設定
st.set_page_config(page_title="記念日＆予定日管理", page_icon="🗓️")

# タイトル
st.title("🗓️ 記念日＆予定日管理")

# 今日の日付
today = date.today()
st.write(f"今日は **{today}** です")

# --- セクション1：あの日から何日目？ ---
st.header("❤️ 記念日カウンター")
anniversary_date = st.date_input(
    "初めて会った日はいつですか？",
    value=date(2025, 12, 20),
    key="anniversary"
)

days_passed = (today - anniversary_date).days + 1

if days_passed < 1:
    st.info("まだその日は来ていないようです。")
else:
    st.success(f"あの日から今日で **{days_passed}** 日目です ✨")

st.divider() # 区切り線

# --- セクション2：次に会う日までのカウントダウン ---
st.header("⏳ 次に会う日へのカウントダウン")

# 次に会う日を選択（デフォルトは今日から1週間後に設定）
from datetime import timedelta
future_default = today + timedelta(days=7)

next_meet_date = st.date_input(
    "次に会う予定日はいつ？",
    value=future_default,
    key="next_meet"
)

# 残り日数の計算
days_until = (next_meet_date - today).days

if days_until > 0:
    st.info(f"次に会えるまで、あと **{days_until}** 日です 🎁")
    # プログレスバーなどで視覚的に見せるのも面白いです
    st.progress(min(1.0, 1 / (days_until + 1))) 
elif days_until == 0:
    st.balloons()
    st.warning("✨ **ついに今日です！楽しみですね！** ✨")
else:
    st.error("その日はもう過ぎています。新しい予定を立てましょう！")

st.divider()