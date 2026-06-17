import ssl
ssl._create_default_https_context = ssl._create_unverified_context

import streamlit as st
from google import genai

# 1. 隠し部屋から自動で鍵を読み込んでAIを起動！
client = genai.Client()

st.title("⚖️ 格闘家専用・動的減量ロードマップAI")

current_weight = st.number_input("現在の体重 (kg)", min_value=0.0, value=70.0, step=0.1)
target_weight = st.number_input("目標の階級体重 (kg)", min_value=0.0, value=65.0, step=0.1)
days_remaining = st.number_input("試合までの残り日数 (日)", min_value=1, value=14, step=1)

# TODO: ここに「1日あたりの減量ノルマ」を計算するロジックを書く
# 例: daily_quota = (current_weight - target_weight) / days_remaining

if st.button("🔥 減量リカバリー策を錬成"):
    with st.spinner("コーナーで熱い減量プランを錬成中..."):
        try:
            prompt = f"""
            あなたは世界トップクラスの格闘技減量コーチ兼、熱血プロセコンドです。
            以下の選手の減量状況に基づき、試合当日に階級をクリアしつつパフォーマンスを落とさないための
            減量アドバイスを提案してください。

            【選手の減量状況】
            ・現在の体重: {current_weight} kg
            ・目標の階級体重: {target_weight} kg
            ・試合までの残り日数: {days_remaining} 日
            ・減量必要量: {current_weight - target_weight:.1f} kg

            【口調のルール】
            ・格闘技のプロセコンド口調で書くこと。熱く、具体的で、男気あふれるセコンド口調。
            ・選手に直接語りかける「お前は〜しろ！」という熱いトーンで。

            【出力内容（厳守）】
            1. 現状の減量ペースに対するセコンドからの一言（厳しさ・励ましを状況に応じて）
            2. 残り日数に応じた「1日あたりの減量ノルマ」と現実的な進め方
            3. 水抜きのタイミングと具体的な手順（いつから、どの程度、何に気をつけるか）
            4. 食事制限のコツ（何を食べる・避ける、タイミング、リカバリー食の考え方）
            5. パフォーマンスを落とさないためのリカバリー策（睡眠、軽い運動、メンタル面）
            6. セコンドからの最後の熱い一押し
            """

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )

            st.session_state["roadmap_text"] = response.text
            st.success("錬成完了！減量ロードマップを確認しろ！")

        except Exception as e:
            st.error(f"エラーが発生しました: {e}")

if "roadmap_text" in st.session_state:
    st.markdown("---")
    st.subheader("📋 錬成された減量リカバリー策")
    st.markdown(st.session_state["roadmap_text"])



# --- ここからあなたの手でロジックを埋め込む！ ---

# 1. あと何kg落とす必要があるかを計算
total_lose_weight = current_weight - target_weight

# 2. 1日あたり何g落とせばいいかを計算（1kg = 1000g）
if days_remaining > 0:
    daily_target_g = (total_lose_weight * 1000) / days_remaining
else:
    daily_target_g = 0

# 3. 画面に計算結果をデカデカと表示！
st.metric(label="📊 総減量幅", value=f"{total_lose_weight:.2f} kg")
st.metric(label="🏃‍♂️ 1日あたりのノルマ", value=f"{daily_target_g:.0f} g / 日")

# 4. 【条件分岐】もし1日1kg（1000g）以上落とさないといけない超過酷モードなら警告を出す！
if daily_target_g > 1000:
    st.error("🚨 警告：今のペースのままでは危険すぎる！水抜きや急激な減量対策が必要です！")
else:
    st.success("👍 順調：計画的な減量ペースです。このままキープしていこう！")