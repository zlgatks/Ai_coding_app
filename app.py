import streamlit as st
from collections import Counter
import anthropic
import os

st.title("📝 テキスト分析ツール")

# サイドバーでAPI Key設定
with st.sidebar:
    st.header("⚙️ 設定")
    api_key = st.text_input("Claude API Key", type="password", help="AnthropicのAPIキーを入力してください")
    st.markdown("[APIキーの取得方法](https://console.anthropic.com/)")

# テキスト入力エリア
text = st.text_area("分析したいテキストを入力してください", height=200)

if text:
    st.subheader("📊 基本分析")
    
    # 文字数
    char_count = len(text)
    char_count_no_space = len(text.replace(" ", "").replace("　", ""))
    
    # 単語数
    words = text.split()
    word_count = len(words)
    
    # 行数
    lines = text.split("\n")
    line_count = len(lines)
    
    # 結果表示
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("文字数", char_count)
    col2.metric("文字数（空白除く）", char_count_no_space)
    col3.metric("単語数", word_count)
    col4.metric("行数", line_count)
    
    # 頻出単語
    st.subheader("🔤 頻出単語 Top 10")
    word_freq = Counter(words)
    top_words = word_freq.most_common(10)
    
    for word, count in top_words:
        st.write(f"**{word}**: {count}回")
    
    # AI分析（APIキーがある場合のみ）
    if api_key:
        st.subheader("🤖 AI分析")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📄 要約を生成"):
                with st.spinner("要約を生成中..."):
                    try:
                        client = anthropic.Anthropic(api_key=api_key)
                        
                        message = client.messages.create(
                            model="claude-sonnet-4-20250514",
                            max_tokens=1000,
                            messages=[
                                {
                                    "role": "user",
                                    "content": f"以下のテキストを簡潔に要約してください：\n\n{text}"
                                }
                            ]
                        )
                        
                        summary = message.content[0].text
                        st.success("要約完了！")
                        st.write(summary)
                    except Exception as e:
                        st.error(f"エラーが発生しました: {str(e)}")
        
        with col2:
            if st.button("💭 感情分析"):
                with st.spinner("感情を分析中..."):
                    try:
                        client = anthropic.Anthropic(api_key=api_key)
                        
                        message = client.messages.create(
                            model="claude-sonnet-4-20250514",
                            max_tokens=1000,
                            messages=[
                                {
                                    "role": "user",
                                    "content": f"""以下のテキストの感情を分析してください。
                                    
分析項目：
- 全体的な感情（ポジティブ/ネガティブ/中立）
- 主な感情（喜び、悲しみ、怒り、驚き、恐れなど）
- 感情の強度（1-10のスケール）
- 簡単な説明

テキスト：
{text}"""
                                }
                            ]
                        )
                        
                        sentiment = message.content[0].text
                        st.success("分析完了！")
                        st.write(sentiment)
                    except Exception as e:
                        st.error(f"エラーが発生しました: {str(e)}")
    else:
        st.info("💡 要約と感情分析を使うには、サイドバーでClaude API Keyを入力してください")
