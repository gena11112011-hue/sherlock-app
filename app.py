import streamlit as st
from ddgs import DDGS

def clean(text):
    text = text.lower()
    for a, b in [("أ", "ا"), ("إ", "ا"), ("آ", "ا"), ("ة", "ه"), ("ى", "ي")]:
        text = text.replace(a, b)
    return text

lang = st.radio("Language / اللغة", ["العربية", "English"], horizontal=True)
ar = lang == "العربية"

st.title("🔎 البحث بالاسم" if ar else "🔎 Search by name")
first = st.text_input("الاسم" if ar else "Name").strip()
father = st.text_input("اسم الأب" if ar else "Father's name").strip()

if st.button("بحث" if ar else "Search") and first and father:
    name = f"{first} {father}"
    for site in ["facebook.com", "instagram.com", "tiktok.com"]:
        st.subheader(site)
        try:
            results = DDGS().text(f'site:{site} "{name}"', max_results=20)
        except Exception as error:
            st.caption(str(error))
            continue
        found = [r for r in results
                 if all(clean(w) in clean(r["title"]) for w in name.split())]
        for r in found:
            st.link_button(r["title"], r["href"])
        if not found:
            st.write("مفيش نتايج مطابقة" if ar else "No matches")
