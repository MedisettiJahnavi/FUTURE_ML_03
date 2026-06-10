from flask import Flask, render_template
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
from resume_parser import extract_text
from text_preprocessing import preprocess
from similarity import calculate_similarity

app = Flask(__name__)

@app.route('/')
def home():

    resume_folder = "resumes"

    resumes = []
    filenames = []

    for file in os.listdir(resume_folder):
        
        if file.endswith(('.pdf', '.docx')):

            path = os.path.join(resume_folder, file)

            text = extract_text(path)

            text = preprocess(text)

            resumes.append(text)

            filenames.append(file)

    with open(
        "resumes/job_description.txt",
        "r",
        encoding="utf-8"
    ) as f:

        jd = preprocess(f.read())

    scores = calculate_similarity(jd, resumes)

    result = []

    for name, score in zip(filenames, scores):

        result.append({
            "name": name,
            "score": round(score * 100, 2)
        })

    result = sorted(
        result,
        key=lambda x: x['score'],
        reverse=True
    )

    return render_template(
        "index.html",
        results=result
    )

@app.route('/results')
def results():
    return home()
if __name__ == "__main__":
    app.run(debug=True)