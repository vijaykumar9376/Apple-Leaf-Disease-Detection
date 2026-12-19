\
@echo off
echo === APPLE LEAF DETECTION — FULL SETUP ===
python -m venv venv
call venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
pip install kaggle pyngrok
echo Ensure %USERPROFILE%\.kaggle\kaggle.json exists (Kaggle API token).
python setup_dataset.py
python train.py
python start_with_ngrok.py
pause
