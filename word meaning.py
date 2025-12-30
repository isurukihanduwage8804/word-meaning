import streamlit as st
import nltk
from nltk.corpus import wordnet

# පිටුවේ සැකසුම්
st.set_page_config(page_title="වචන ගවේෂක (No API)", page_icon="📖")

# NLTK දත්ත බාගත කිරීම (මෙය Streamlit සර්වර් එකේදී එකවරක් සිදුවේ)
@st.cache_resource
def download_nltk_data():
    nltk.download('wordnet')
    nltk.download('omw-1.4')

download_nltk_data()

st.title("📖 සරල සමාන වචන ගවේෂකය")
st.write("මෙය Google AI භාවිත නොකරන බැවින් ඉතා වේගවත් වේ (ඉංග්‍රීසි වචන සඳහා පමණි).")

# වචනය ඇතුළත් කිරීම
word = st.text_input("ඉංග්‍රීසි වචනයක් ටයිප් කරන්න:", placeholder="උදා: Happy, Fast, Small...")

if word:
    synonyms = []
    
    # WordNet දත්ත ගබඩාව පරීක්ෂා කිරීම
    for syn in wordnet.synsets(word):
        for l in syn.lemmas():
            # මුල් වචනය නොවන වෙනත් වචන 3ක් එකතු කරගැනීම
            if l.name().lower() != word.lower() and l.name() not in synonyms:
                synonyms.append(l.name())
            if len(synonyms) >= 3:
                break
        if len(synonyms) >= 3:
            break
            
    # ප්‍රතිඵල පෙන්වීම
    if synonyms:
        st.subheader(f"'{word}' සඳහා සමාන වචන:")
        for i, s in enumerate(synonyms, 1):
            st.success(f"{i}. {s.replace('_', ' ')}")
    else:
        st.warning("සමාන වචන සොයාගත නොහැකි විය. කරුණාකර වෙනත් වචනයක් උත්සාහ කරන්න.")

st.markdown("---")
st.info("සටහන: මෙම ක්‍රමය ක්‍රියා කරන්නේ ඉංග්‍රීසි වචන සඳහා පමණි.")
