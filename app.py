import streamlit as st
import json

st.title("英単語Ankiデッキ作成")

json_text = st.text_area(
    "JSONを貼り付けてください",
    height=300
)

if st.button("確認"):

    try:
        data = json.loads(json_text)

        st.success("JSON OK")

        st.json(data)

    except Exception as e:
        st.error(f"エラー: {e}")
