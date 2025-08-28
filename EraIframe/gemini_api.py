from flask import Flask, request, jsonify
import google.generativeai as genai
import os

genai.configure(api_key="AIzaSyBvfNfqPcC3ptyWEmn6sRoHj_j6Ij7d3GI")

model = genai.GenerativeModel(model_name="gemini-1.5-flash")


app = Flask(__name__, static_url_path="", static_folder=".")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    prompt = data.get("prompt", "")
    if not prompt:
        return jsonify({"response": "Không có dữ liệu được gửi."}), 400

    try:
        response = model.generate_content(prompt)
        return jsonify({"response": response.text})
    except Exception as e:
        print(" LỖI GỌI GEMINI:", str(e))
        return jsonify({"response": f"Lỗi server: {str(e)}"}), 500

@app.route("/")
def index():
    return app.send_static_file("index.html")

if __name__ == "__main__":
    app.run(debug=True)
