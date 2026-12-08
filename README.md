# Plant Doctor (Streamlit app)

## Folder layout
```
plant_doctor_app/
├── app.py            # Streamlit app + offline TFLite inference
├── ui.py             # design: CSS + HTML blocks
├── disease_info.py   # symptoms / cause / remedy in English, Hindi, Marathi
├── requirements.txt
└── model/
    ├── plant_disease_model.tflite   <- from the Colab zip
    └── labels.txt                   <- from the Colab zip
```

## Run
```
pip install -r requirements.txt
streamlit run app.py
```
After the first install the app works with no internet (the model and all text are local).
On a phone: run it on a laptop and open the "Network URL" shown in the terminal from a phone on the same Wi-Fi.

## Notes
- Below 50% confidence the app says "not sure" instead of guessing (`CONFIDENCE_MIN` in app.py).
- Remedies are general guidance; always follow the pesticide label and local agriculture-officer advice.
- To add a crop/disease: add it to `CROPS` / `DISEASES` / `_KEYWORDS` in disease_info.py.
