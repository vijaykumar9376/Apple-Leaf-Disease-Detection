APPLE LEAF DISEASE DETECTION - FULL (OPTION A)

How to use (Windows):
1) Place your Kaggle API key file here:
   %USERPROFILE%\.kaggle\kaggle.json
   (Create folder .kaggle if needed.)

2) Extract this ZIP, open folder in VS Code.
3) Open Terminal and run:
   run_all.bat

What run_all.bat does:
- Creates venv and installs packages.
- Downloads PlantVillage dataset from Kaggle and extracts Apple folders.
- Trains MobileNetV2 and saves model.h5 and labels.json.
- Starts Flask app and opens ngrok public URL (printed in terminal).

Notes:
- Training on CPU may take long (several hours). For demo, consider using pre-trained model.h5.
- If PowerShell blocks activation, open Command Prompt and run: venv\Scripts\activate.bat
- If you just want to run the app without training, copy a pre-trained model.h5 + labels.json into project root and run: python app.py
