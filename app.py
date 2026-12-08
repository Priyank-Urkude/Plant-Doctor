"""Plant Doctor - offline plant leaf disease detection (Streamlit + TensorFlow Lite).

Run:  streamlit run app.py
Needs: model/plant_disease_model.tflite and model/labels.txt (from the Colab zip).
"""
import base64
import io
import time
from pathlib import Path

import numpy as np
import streamlit as st
from PIL import Image, ImageOps

import ui
from disease_info import CROPS, DISEASES, LANGS, UI, parse_label

MODEL_PATH = Path(__file__).parent / "model" / "plant_disease_model.tflite"
LABELS_PATH = Path(__file__).parent / "model" / "labels.txt"
CONFIDENCE_MIN = 50.0   # below this we say "not sure" instead of guessing

st.set_page_config(page_title="Plant Doctor", page_icon="🌿", layout="centered",
                   initial_sidebar_state="collapsed")
st.markdown(ui.CSS, unsafe_allow_html=True)


# ---------------------------------------------------------------- model ----
def _interpreter_class():
    try:                                    # lightest option: pip install ai-edge-litert
        from ai_edge_litert.interpreter import Interpreter
        return Interpreter
    except ImportError:
        pass
    try:                                    # older lightweight runtime
        from tflite_runtime.interpreter import Interpreter
        return Interpreter
    except ImportError:
        import tensorflow as tf             # full TensorFlow also works
        return tf.lite.Interpreter


@st.cache_resource(show_spinner="Loading model…")
def load_model():
    interp = _interpreter_class()(model_path=str(MODEL_PATH))
    interp.allocate_tensors()
    labels = [l.strip() for l in LABELS_PATH.read_text(encoding="utf-8").splitlines() if l.strip()]
    return interp, labels


@st.cache_data(show_spinner=False, max_entries=20)
def predict(image_bytes: bytes):
    """Returns (probabilities, milliseconds). Cached so changing the language does not re-run the model."""
    interp, _ = load_model()
    inp, out = interp.get_input_details()[0], interp.get_output_details()[0]
    h, w = int(inp["shape"][1]), int(inp["shape"][2])
    img = ImageOps.exif_transpose(Image.open(io.BytesIO(image_bytes))).convert("RGB")
    x = np.asarray(img.resize((w, h), Image.BILINEAR), dtype=np.float32)[None, ...]   # 0-255, same as training
    t0 = time.perf_counter()
    interp.set_tensor(inp["index"], x)
    interp.invoke()
    probs = interp.get_tensor(out["index"])[0].astype(float)
    return probs, int((time.perf_counter() - t0) * 1000)


def to_b64(image_bytes: bytes, max_side=900) -> str:
    img = ImageOps.exif_transpose(Image.open(io.BytesIO(image_bytes))).convert("RGB")
    img.thumbnail((max_side, max_side))
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=85)
    return base64.b64encode(buf.getvalue()).decode()


def describe(label: str, lang: str):
    """Label from the model -> display texts in the chosen language."""
    crop, disease = parse_label(label)
    d = DISEASES.get(disease)
    crop_info = CROPS.get(crop)
    if d is None:                                   # label we have no text for
        nice = label.replace("___", " - ").replace("_", " ")
        return dict(name=nice, crop=crop_info[lang] if crop_info else "", emoji=crop_info["emoji"] if crop_info else "",
                    cause="", symptoms="", steps=[], healthy=False)
    return dict(name=d["name"][lang], crop=crop_info[lang] if crop_info else "",
                emoji=crop_info["emoji"] if crop_info else "", cause=d["cause"][lang],
                symptoms=d["symptoms"][lang], steps=d["steps"][lang], healthy=(disease == "healthy"))


def display_name(label: str, lang: str) -> str:
    d = describe(label, lang)
    return f'{d["crop"]} – {d["name"]}' if d["crop"] else d["name"]


# ------------------------------------------------------------------ page ----
lang_name = st.radio("Language", list(LANGS), horizontal=True, label_visibility="collapsed", key="lang")
lang = LANGS[lang_name]
T = UI[lang]
if lang != "en":   # letter-spacing breaks Devanagari conjuncts
    st.markdown("<style>.pd-kicker,.pd-sec,.pd-state,.pd-ring small{letter-spacing:0 !important;}</style>", unsafe_allow_html=True)

st.markdown(ui.hero(T), unsafe_allow_html=True)
st.markdown(ui.how_it_works(T), unsafe_allow_html=True)
st.markdown(ui.section(T["choose"]), unsafe_allow_html=True)

mode = st.radio("mode", [T["opt_cam"], T["opt_up"]], horizontal=True, label_visibility="collapsed", key="mode")
if mode == T["opt_cam"]:
    shot = st.camera_input(T["cam_label"], label_visibility="collapsed")
else:
    shot = st.file_uploader(T["up_label"], type=["jpg", "jpeg", "png"], label_visibility="collapsed")

if not MODEL_PATH.exists() or not LABELS_PATH.exists():
    st.error("Model files not found. Copy plant_disease_model.tflite and labels.txt into the model/ folder.")
    st.stop()

if shot is not None:
    image_bytes = shot.getvalue()
    _, labels = load_model()
    probs, ms = predict(image_bytes)
    order = np.argsort(probs)[::-1]
    top = int(order[0])
    pct = float(probs[top]) * 100
    img_b64 = to_b64(image_bytes)
    info = describe(labels[top], lang)
    alts = [(display_name(labels[i], lang), float(probs[i]) * 100) for i in order[1:3]]

    st.markdown(ui.section(T["result"]), unsafe_allow_html=True)

    if pct < CONFIDENCE_MIN:
        st.markdown(ui.unsure_top(T, img_b64, display_name(labels[top], lang), pct), unsafe_allow_html=True)
    else:
        state = "healthy" if info["healthy"] else "disease"
        st.markdown(ui.result_top(T, img_b64, state, pct, info["name"], info["crop"], info["emoji"],
                                  info["cause"], info["symptoms"], info["steps"]), unsafe_allow_html=True)
        report = ui.report_html(T, img_b64, info["name"], info["crop"], info["cause"], pct,
                                info["symptoms"], info["steps"], ms)
        st.download_button(T["download"], report, file_name="plant_doctor_report.html", mime="text/html")

    st.markdown(ui.result_bottom(T, alts, ms), unsafe_allow_html=True)
else:
    st.markdown(f'<div class="pd-foot" style="margin-top:34px">{ui.e(T["footer"])}</div>', unsafe_allow_html=True)
