from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """<!DOCTYPE html>
<html>
<head><title>Sunshine App</title></head>
<body style="display:flex;justify-content:center;align-items:center;height:100vh;margin:0;background:#87CEEB;font-family:sans-serif">
  <div style="text-align:center">
    <div style="font-size:150px">☀️</div>
    <h1 style="color:#FF8C00">Hello, World!</h1>
    <p style="color:#333">Deployed on GCP Cloud Run with Terraform</p>
  </div>
</body>
</html>"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
