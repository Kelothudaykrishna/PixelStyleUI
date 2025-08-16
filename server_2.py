from flask import Flask, request, jsonify
from utils import label_image

app = Flask(__name__)

@app.route("/label_image", methods=["POST"])
def label_image_route():
    image_url = request.json["image_url"]
    return jsonify({"label": label_image(image_url)})

if __name__ == "__main__":
    app.run(debug=True)