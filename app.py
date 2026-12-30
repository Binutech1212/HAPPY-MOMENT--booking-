
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Happy Moment</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {
                margin: 0;
                font-family: Arial, sans-serif;
                background: #101b35;
                color: white;
                text-align: center;
            }
            header {
                padding: 60px 20px;
                background: linear-gradient(135deg, #101b35, #d88922);
            }
            h1 { color: #ffd27a; font-size: 42px; }
            p { font-size: 18px; }
            .button {
                display: inline-block;
                padding: 14px 25px;
                margin-top: 20px;
                background: #e5a43c;
                color: #101b35;
                text-decoration: none;
                border-radius: 8px;
                font-weight: bold;
            }
        </style>
    </head>
    <body>
        <header>
            <h1>Happy Moment</h1>
            <p>Make Every Celebration Special ✨</p>
            <p>Beautiful birthday decorations and unforgettable moments.</p>
            <a class="button" href="https://wa.me/251928297229">
                Book Your Celebration
            </a>
        </header>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
