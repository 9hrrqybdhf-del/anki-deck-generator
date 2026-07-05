import streamlit as st
import json
import genanki
import random
import tempfile
import os

st.title("英単語Ankiデッキ作成")

json_text = st.text_area("JSONを貼り付けてください", height=300)

def create_anki_deck(data):
    deck_id = random.randrange(1 << 30, 1 << 31)
    model_id = random.randrange(1 << 30, 1 << 31)

    model = genanki.Model(
        model_id,
        "Simple Model",
        fields=[
            {"name": "Word"},
            {"name": "Meaning"},
        ],
        templates=[
            {
                "name": "Card 1",
                "qfmt": "{{Word}}",
                "afmt": "{{FrontSide}}<hr id='answer'>{{Meaning}}",
            },
        ],
    )

    deck = genanki.Deck(deck_id, "English Vocabulary Deck")

    for item in data:
        note = genanki.Note(
            model=model,
            fields=[item["word"], item["word_meaning"]],
        )
        deck.add_note(note)

    file_path = os.path.join(tempfile.gettempdir(), "deck.apkg")
    genanki.Package(deck).write_to_file(file_path)

    return file_path


if st.button("Ankiデッキ生成"):
    try:
        data = json.loads(json_text)

        file_path = create_anki_deck(data)

        st.success("Ankiデッキ作成完了！")

        with open(file_path, "rb") as f:
            st.download_button(
                "📥 .apkgをダウンロード",
                f,
                file_name="english_deck.apkg"
            )

    except Exception as e:
        st.error(f"エラー: {e}")