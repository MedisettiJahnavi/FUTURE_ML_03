from flask import Flask, render_template
import os
import sys

# Add utils to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'utils'))

from resume_parser import extract_text
from text_preprocessing import preprocess
from similarity import calculate_similarity

app = Flask(__name__)

@app.route('/')
def home():
    resume_folder = "resumes"
    resumes = []
    filenames = []
    errors = []

    try:
        # Check if resumes folder exists
        if not os.path.exists(resume_folder):
            return "<h1>Error</h1><p>Resumes folder not found!</p>", 500
        
        # Get list of resume files
        all_files = os.listdir(resume_folder)
        print(f"Files in resumes folder: {all_files}")
        
        for file in all_files:
            if file.endswith(('.pdf', '.docx', '.txt')):
                path = os.path.join(resume_folder, file)
                try:
                    text = extract_text(path)
                    if text.strip():  # Only process if text was extracted
                        text = preprocess(text)
                        resumes.append(text)
                        filenames.append(file)
                        print(f"Successfully processed: {file}")
                    else:
                        errors.append(f"No text extracted from {file}")
                except Exception as e:
                    print(f"Error processing {file}: {e}")
                    errors.append(f"Error processing {file}: {str(e)}")

        if not resumes:
            error_msg = "<h1>Warning</h1><p>No resumes could be processed.</p>"
            if errors:
                error_msg += "<h3>Errors:</h3><ul>"
                for err in errors:
                    error_msg += f"<li>{err}</li>"
                error_msg += "</ul>"
            return error_msg, 400

        # Read job description
        if not os.path.exists("resumes/job_description.txt"):
            return "<h1>Error</h1><p>Job description file not found!</p>", 500
            
        with open("resumes/job_description.txt", "r", encoding="utf-8") as f:
            jd_text = f.read()
            if not jd_text.strip():
                return "<h1>Error</h1><p>Job description is empty!</p>", 500
            jd = preprocess(jd_text)

        scores = calculate_similarity(jd, resumes)

        result = []
        for name, score in zip(filenames, scores):
            result.append({
                "name": name,
                "score": round(score * 100, 2)
            })

        result = sorted(result, key=lambda x: x['score'], reverse=True)

        return render_template("index.html", results=result)

    except Exception as e:
        print(f"Fatal error: {e}")
        return f"<h1>Error</h1><p>{str(e)}</p>", 500


if __name__ == "__main__":
    print("Starting Flask server on http://127.0.0.1:5000")
    app.run(debug=True, host='127.0.0.1', port=5000)
