# LapWorth AI — Sunny Kumar
Topic 47 | BCA AIML, semester 3 | Regression

## Windows terminal (PowerShell)
Use Python 3.11 or 3.12. Extract ZIP and open terminal inside this folder.

```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe train.py
.venv\Scripts\python.exe -m streamlit run webapp/app.py
```

Linux/macOS: replace `py` with `python3` and `.venv\Scripts\python.exe` with `.venv/bin/python`.

The first training run downloads the original Kaggle dataset using KaggleHub. If that fails, download https://www.kaggle.com/datasets/muhammetvarl/laptop-price and place the extracted CSV in `data/`, then run training again. No fabricated dataset is included.

Open http://localhost:8501 if the browser does not open automatically. Stop with Ctrl+C.

Training generates the raw/cleaned data, model, charts, statistics, audit and PDF report. The notebook is provided as a reproducible entry point. Run it from your terminal after installation:

```powershell
.venv\Scripts\python.exe execute_notebook.py
```

The original prices are in EUR and historical, not today's live prices. Add your college roll number and review the generated results and chart interpretations before submitting.
