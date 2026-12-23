import re, subprocess, sys
import streamlit as st

st.title("🔎 Username Search")
name = st.text_input("Username").strip()

if st.button("Search"):
    if not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]{0,29}", name):
        st.error("Enter a valid username")
    else:
        with st.spinner("Searching..."):
            result = subprocess.run(
                [sys.executable, "-m", "sherlock_project", name,
                 "--print-found", "--no-color", "--timeout", "10"],
                capture_output=True, text=True)
        found = [l for l in result.stdout.splitlines() if l.startswith("[+]")]
        if found:
            for line in found:
                st.write(line[4:])
        elif result.returncode != 0:
            st.code(result.stderr)
        else:
            st.info("No results")
