import os
import tempfile

import streamlit as st

from utils.audio import get_audio
from core.transcriber import transcribe_audio
from core.analyzer import analyze_meeting
from core.rag import build_vector_store
from core.chat import build_rag_chain, ask

# ---------- Page setup ----------
st.set_page_config(page_title="AI Meeting Assistant", page_icon="🎙️", layout="wide")
st.title("🎙️ AI Meeting Assistant")

# ---------- Session state: values that must survive reruns ----------
DEFAULTS = {"transcript": None, "analysis": None, "chain": None, "messages": []}
for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ---------- Helpers ----------
def save_upload(uploaded_file) -> str:
    """Streamlit gives an in-memory file; our audio code needs a real path."""
    os.makedirs("downloads", exist_ok=True)
    suffix = os.path.splitext(uploaded_file.name)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix, dir="downloads") as tmp:
        tmp.write(uploaded_file.getbuffer())
    return tmp.name


def run_pipeline(source: str):
    """audio -> transcript -> analysis -> vector store -> chat chain."""
    with st.status("Processing meeting...", expanded=True) as status:
        st.write("Getting audio...")
        audio_path = get_audio(source)

        st.write("Transcribing (this can take a while)...")
        result = transcribe_audio(audio_path)
        # works whether transcribe_audio returns a dict or a plain string
        transcript = result["text"] if isinstance(result, dict) else result

        st.write("Analyzing meeting...")
        analysis = analyze_meeting(transcript)

        st.write("Indexing transcript for chat...")
        db = build_vector_store(transcript)
        chain = build_rag_chain(db)

        status.update(label="Done!", state="complete", expanded=False)

    st.session_state.transcript = transcript
    st.session_state.analysis = analysis
    st.session_state.chain = chain
    st.session_state.messages = []  # new meeting -> fresh chat


def render_analysis(analysis):
    # NOTE: field names below must match your Pydantic model from Stage 4.
    data = analysis.model_dump() if hasattr(analysis, "model_dump") else dict(analysis)

    st.subheader("Summary")
    st.write(data.get("summary") or "No summary.")

    st.subheader("Action items")
    items = data.get("action_items") or []
    if items:
        st.table(items)
    else:
        st.write("None found.")

    st.subheader("Key decisions")
    decisions = data.get("key_decisions") or []
    if decisions:
        for d in decisions:
            st.markdown(f"- {d}")
    else:
        st.write("None found.")

    st.subheader("Open questions")
    questions = data.get("open_questions") or []
    if questions:
        for q in questions:
            st.markdown(f"- {q}")
    else:
        st.write("None found.")


# ---------- Sidebar: input ----------
with st.sidebar:
    st.header("Input")
    url = st.text_input("YouTube URL")
    uploaded = st.file_uploader(
        "Or upload audio/video", type=["mp3", "wav", "mp4", "m4a", "mkv"]
    )
    analyze_clicked = st.button("Analyze", type="primary")

if analyze_clicked:
    if not url.strip() and uploaded is None:
        st.warning("Please paste a YouTube URL or upload a file first.")
    else:
        try:
            source = url.strip() if url.strip() else save_upload(uploaded)
            run_pipeline(source)
        except Exception as e:
            st.error(f"Something went wrong: {e}")

# ---------- Main area: results ----------
tab_transcript, tab_analysis, tab_chat = st.tabs(["Transcript", "Analysis", "Chat"])

with tab_transcript:
    if st.session_state.transcript:
        st.text_area("Transcript", st.session_state.transcript, height=500)
    else:
        st.info("Analyze a meeting from the sidebar to see the transcript.")

with tab_analysis:
    if st.session_state.analysis:
        render_analysis(st.session_state.analysis)
    else:
        st.info("Analyze a meeting from the sidebar to see the analysis.")

with tab_chat:
    if st.session_state.chain is None:
        st.info("Analyze a meeting first, then ask questions here.")
    else:
        # redraw history on every rerun
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

        if question := st.chat_input("Ask about the meeting"):
            st.session_state.messages.append({"role": "user", "content": question})
            with st.chat_message("user"):
                st.write(question)

            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    try:
                        answer = ask(st.session_state.chain, question)
                    except Exception as e:
                        answer = f"Error: {e}"
                st.write(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
