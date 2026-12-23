from urllib.parse import quote_plus
import streamlit as st

lang = st.radio("Language / اللغة", ["العربية", "English"], horizontal=True)
ar = lang == "العربية"

st.title("🔎 البحث بالاسم" if ar else "🔎 Search by name")
first = st.text_input("الاسم" if ar else "Name").strip()
father = st.text_input("اسم الأب (اختياري)" if ar else "Father's name (optional)").strip()

if first:
    name = f"{first} {father}".strip()
    q = quote_plus(name)
    exact = quote_plus(f'"{name}"')
    st.link_button("Facebook", f"https://www.facebook.com/search/people/?q={q}")
    st.link_button("TikTok", f"https://www.tiktok.com/search/user?q={q}")
    st.link_button("Instagram", f"https://www.google.com/search?q=site:instagram.com+{exact}")
    st.caption("ممكن يطلع ناس كتير بنفس الاسم." if ar
               else "Many people may share the same name.")
