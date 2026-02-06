import streamlit as st
from konlpy.tag import Okt
from collections import Counter
import matplotlib.pyplot as plt
from matplotlib import font_manager, rc
import platform


# [설정] 한글 깨짐 방지를 위한 폰트 설정
def set_korean_font():
    if platform.system() == 'Windows':
        font_name = font_manager.FontProperties(fname="c:/Windows/Fonts/malgun.ttf").get_name()
        rc('font', family=font_name)
    elif platform.system() == 'Darwin':  # Mac
        rc('font', family='AppleGothic')
    plt.rcParams['axes.unicode_minus'] = False


# [기능 2 & 3] 전처리: 2글자 이상의 명사 추출
def preprocess_text(text):
    okt = Okt()
    # 명사 추출 후 2글자 이상만 필터링
    nouns = [word for word in okt.nouns(text) if len(word) >= 2]
    return nouns


# [기능 4] 단어 빈도 계산
def get_frequencies(words):
    return Counter(words).most_common(10)  # 상위 10개 추출


# [기능 5] 막대그래프 시각화
def visualize_data(counts):
    if not counts:
        return

    words, values = zip(*counts)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(words, values, color='skyblue')
    ax.set_title("단어 빈도 TOP 10")
    ax.set_xlabel("단어")
    ax.set_ylabel("빈도수")
    st.pyplot(fig)


# [인터페이스] 메인 UI 구성
def main():
    st.title("📊 단어 빈도 시각화 프로그램")
    set_korean_font()

    # 1. 파일 업로드
    uploaded_file = st.file_uploader("텍스트 파일을 업로드하세요 (.txt)", type="txt")

    if uploaded_file is not None:
        # 파일 내용 읽기
        content = uploaded_file.read().decode("utf-8")

        # 2. 파일 내용 보기
        with st.expander("파일 내용 보기"):
            st.text(content)

        # 전처리 수행
        processed_words = preprocess_text(content)

        # 3. 전처리 결과 표시
        st.subheader("🔍 전처리 결과 (2글자 이상 명사)")
        st.write(", ".join(processed_words[:50]) + ("..." if len(processed_words) > 50 else ""))

        # 4. 단어 빈도 계산
        word_counts = get_frequencies(processed_words)
        st.subheader("📈 단어 빈도")
        st.table(word_counts)

        # 5. 시각화
        st.subheader("📊 시각화")
        visualize_data(word_counts)


if __name__ == "__main__":
    main()