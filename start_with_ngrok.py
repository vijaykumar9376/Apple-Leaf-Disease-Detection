import subprocess
from pyngrok import ngrok

if __name__ == '__main__':
    port = 5000
    try:
        tunnel = ngrok.connect(port)
        print("🌐 Public tunnel (ngrok):", tunnel.public_url)
    except Exception as e:
        print("ngrok error:", e)
    subprocess.call(["python", "app.py"])
