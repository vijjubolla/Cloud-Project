
from flask import Flask, request, jsonify
from google.cloud import vision
import os

app = Flask(__name__)

@app.get('/')
def home():
    return '''
    <html>
      <head><title>Image to Text (GCP Vision + Cloud Run)</title></head>
      <body style="font-family: sans-serif; max-width: 700px; margin: 40px auto;">
        <h2>Image to Text (GCP Vision + Cloud Run)</h2>
        <p>Upload an image; the app will extract text using Google Cloud Vision API.</p>
        <form method="post" enctype="multipart/form-data" action="/extract">
          <input type="file" name="file" accept="image/*" required />
          <button type="submit">Extract Text</button>
        </form>
        <p style="margin-top:20px; font-size: 12px; color: #555;">
          Tip: For local run, set GOOGLE_APPLICATION_CREDENTIALS to your service account JSON before starting the app.
        </p>
      </body>
    </html>
    '''

@app.post('/extract')
def extract():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    f = request.files['file'].read()
    if not f:
        return jsonify({'error': 'Empty file'}), 400

    try:
        client = vision.ImageAnnotatorClient()  # Uses ADC: env var locally, service account on Cloud Run
        image = vision.Image(content=f)
        resp = client.text_detection(image=image)
        if resp.error.message:
            return jsonify({'error': resp.error.message}), 500
        texts = resp.text_annotations
        full_text = texts[0].description if texts else ""
        return jsonify({'text': full_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', '8080'))
    app.run(host='0.0.0.0', port=port)
