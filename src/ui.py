"""Streamlit user interface for the Language Translation Tool."""

import pyperclip
import streamlit as st

from src.config import MAX_INPUT_BYTES, load_api_config
from src.languages import get_language_names
from src.translator import (
    SameLanguageError,
    TranslationError,
    get_utf8_byte_length,
    translate_text,
)


def _init_session_state() -> None:
    """Initialize Streamlit session state keys if they do not exist."""
    defaults = {
        "input_text": "",
        "translated_text": "",
        "status_type": None,
        "status_message": "",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def _clear_fields() -> None:
    """Clear the input text, translated output, and status messages."""
    st.session_state.input_text = ""
    st.session_state.translated_text = ""
    st.session_state.status_type = None
    st.session_state.status_message = ""


def _render_status_message() -> None:
    """Display the current status, warning, or error message if set."""
    status_type = st.session_state.status_type
    message = st.session_state.status_message
    if not message:
        return

    if status_type == "error":
        st.error(message)
    elif status_type == "warning":
        st.warning(message)
    elif status_type == "success":
        st.success(message)


def render_app() -> None:
    """Render the main Language Translation Tool Streamlit interface."""
    st.set_page_config(
        page_title="Language Translation Tool",
        page_icon="🌐",
        layout="centered",
    )

    _init_session_state()
    config = load_api_config()
    language_names = get_language_names()

    st.title("🌐 Language Translation Tool")
    st.caption(
        "Translate text between languages using the MyMemory Translation API."
    )

    col_src, col_tgt = st.columns(2)
    with col_src:
        source_language = st.selectbox(
            "Source Language",
            options=language_names,
            index=0,
        )
    with col_tgt:
        target_language = st.selectbox(
            "Target Language",
            options=language_names,
            index=1,
        )

    st.text_area(
        "Text to Translate",
        key="input_text",
        height=150,
        placeholder="Enter or paste text here...",
    )

    current_bytes = get_utf8_byte_length(st.session_state.input_text.strip())
    if current_bytes > MAX_INPUT_BYTES:
        st.caption(
            f":red[Input size: {current_bytes} / {MAX_INPUT_BYTES} bytes (limit exceeded)]"
        )
    else:
        st.caption(f"Input size: {current_bytes} / {MAX_INPUT_BYTES} bytes")

    col_translate, col_clear = st.columns(2)
    with col_translate:
        translate_clicked = st.button(
            "Translate",
            type="primary",
            use_container_width=True,
        )
    with col_clear:
        st.button(
            "Clear",
            on_click=_clear_fields,
            use_container_width=True,
        )

    if translate_clicked:
        st.session_state.status_type = None
        st.session_state.status_message = ""

        with st.spinner("Translating..."):
            try:
                result = translate_text(
                    text=st.session_state.input_text,
                    source_language=source_language,
                    target_language=target_language,
                    config=config,
                )
                st.session_state.translated_text = result
            except SameLanguageError as exc:
                st.session_state.translated_text = ""
                st.session_state.status_type = "warning"
                st.session_state.status_message = str(exc)
            except TranslationError as exc:
                st.session_state.translated_text = ""
                st.session_state.status_type = "error"
                st.session_state.status_message = str(exc)

    _render_status_message()

    st.text_area(
        "Translated Text",
        value=st.session_state.translated_text,
        height=150,
        disabled=True,
        placeholder="Translation will appear here...",
    )

    if st.button("Copy to Clipboard", disabled=not bool(st.session_state.translated_text)):
        try:
            pyperclip.copy(st.session_state.translated_text)
            st.success("Translated text copied to clipboard!")
        except pyperclip.PyperclipException:
            st.error(
                "Could not access the system clipboard. "
                "Please select and copy the text manually."
            )

    tier_info = (
        "Configured with MYMEMORY_EMAIL (up to 50,000 characters/day)."
        if config.has_email
        else "Running in anonymous free tier (up to 5,000 characters/day)."
    )
    st.divider()
    st.caption(f"API Status: {tier_info}")
