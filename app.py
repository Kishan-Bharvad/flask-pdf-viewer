# from flask import Flask, request, jsonify, render_template, send_file
# import fitz  # PyMuPDF
# import io

# app = Flask(__name__)

# @app.route('/')
# def home():
#     return render_template('index.html')

# @app.route('/upload', methods=['POST'])
# def upload_file():
#     if 'file' not in request.files:
#         return jsonify({"error": "No file part"})
    
#     file = request.files['file']
#     if file.filename == '':
#         return jsonify({"error": "No selected file"})
    
#     if file and file.filename.endswith('.pdf'):
#         try:
#             file_stream = io.BytesIO(file.read())
#             pdf_document = fitz.open(stream=file_stream, filetype="pdf")

#             # Save the file to a temporary location
#             file_stream.seek(0)
#             with open("uploaded.pdf", "wb") as temp_file:
#                 temp_file.write(file_stream.read())

#             return jsonify({"filename": "uploaded.pdf"})
#         except Exception as e:
#             return jsonify({"error": str(e)})
#     else:
#         return jsonify({"error": "Invalid file format"})

# @app.route('/pdf/<filename>')
# def serve_pdf(filename):
#     return send_file(filename, attachment_filename=filename)

# if __name__ == '__main__':
#     app.run(debug=True)




# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


from flask import Flask, request, jsonify, render_template, send_from_directory
import os
import fitz  # PyMuPDF

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"})
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"})
    
    if file and file.filename.endswith('.pdf'):
        try:
            filename = file.filename
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            return jsonify({"filename": filename})
        except Exception as e:
            return jsonify({"error": str(e)})
    else:
        return jsonify({"error": "Invalid file format"})

@app.route('/pdf/<filename>')
def serve_pdf(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True)
