#!/bin/bash
echo '=== APPLE LEAF DETECTION — FULL SETUP ==='
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
pip install kaggle pyngrok
echo 'Ensure ~/.kaggle/kaggle.json exists (Kaggle API token).'
python setup_dataset.py
python train.py
python start_with_ngrok.py
