from flask import Flask, request, send_file, jsonify, send_from_directory
import os
import uuid
import subprocess

app = Flask(__name__, static_folder=".")

DOWNLOAD_DIR = "downloads"

if not os.path.exists(DOWNLOAD_DIR):
    os.makedirs(DOWNLOAD_DIR)

# 🏠 Abre o index.html
@app.route("/")
def home():
    return send_from_directory(".", "index.html")

# ⬇️ Endpoint para download
@app.route("/download", methods=["POST"])
def download():
    data = request.json
    url = data.get("url")

    if not url:
        return jsonify({"error": "URL inválida"}), 400

    try:
        filename = f"{uuid.uuid4()}.mp4"
        filepath = os.path.join(DOWNLOAD_DIR, filename)

        # Usa yt-dlp via python para evitar erro de PATH no Windows
        command = [
            "python",
            "-m",
            "yt_dlp",
            "-f", "mp4",
            "-o", filepath,
            url
        ]

        subprocess.run(command, check=True)

        return send_file(filepath, as_attachment=True)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
