from urllib.parse import quote_plus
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
    q = quote_plus(name)
    links = {
        "facebook": f"https://www.facebook.com/search/people/?q={q}",
        "instagram": f"https://www.google.com/search?q={q}+instagram",
        "tiktok": f"https://www.tiktok.com/search/user?q={q}",
    }
    for site, link in links.items():
        st.subheader(site.title())
        try:
            results = DDGS().text(f"{name} {site}", max_results=30)
        except Exception:
            results = []
        for r in results:
            if f"{site}.com" in r["href"] and all(
                    clean(w) in clean(r["title"]) for w in name.split()):
                st.link_button(r["title"], r["href"])
        st.link_button("دوري بنفسك" if ar else "Search directly", link)
