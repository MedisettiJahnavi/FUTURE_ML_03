# Resume Screening System

A machine learning-based resume screening application that automatically analyzes and ranks resumes against job descriptions.

## 📋 Project Overview

This application uses Natural Language Processing (NLP) and machine learning to:
- Extract text from PDF, DOCX, and TXT resume files
- Preprocess and clean resume text
- Calculate similarity scores between resumes and job descriptions
- Rank resumes by match percentage
- Display results in an interactive web interface

## 🚀 Features

- **Multi-format Support**: Process PDF, DOCX, and TXT resume files
- **NLP Processing**: Tokenization, stopword removal, and text normalization
- **TF-IDF Vectorization**: Advanced text analysis using scikit-learn
- **Similarity Scoring**: Cosine similarity for accurate matching
- **Web Interface**: Beautiful Flask-based dashboard with live results
- **Error Handling**: Robust error handling and validation
- **Responsive Design**: Modern gradient UI with visual indicators

## 📊 Results Display

Resumes are ranked with color-coded match indicators:
- 🟢 **Excellent Match** (70%+)
- 🔵 **Good Match** (50-69%)
- 🟡 **Fair Match** (Below 50%)

## 🛠️ Technology Stack

- **Backend**: Python 3.14, Flask 2.3.3
- **NLP**: NLTK 3.8.1
- **Machine Learning**: scikit-learn 1.3.0
- **Document Processing**: pdfplumber 0.9.0, python-docx 0.8.11
- **Frontend**: HTML5, CSS3, Jinja2 Templates

## 📦 Installation

### Prerequisites
- Python 3.8+
- pip package manager

### Setup Instructions

1. **Clone the repository**
```bash
git clone https://github.com/MedisettiJahnavi/FUTURE_ML_03.git
cd FUTURE_ML_03
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
python app.py
```

4. **Access the web interface**
```
Open your browser and navigate to: http://127.0.0.1:5000
```

## 📁 Project Structure

```
FUTURE_ML_03/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── .gitignore                  # Git ignore rules
├── templates/
│   └── index.html             # Web interface template
├── utils/
│   ├── resume_parser.py       # Document text extraction
│   ├── text_preprocessing.py  # NLP text processing
│   ├── similarity.py          # Similarity calculation
│   └── app.py                 # Legacy Flask app
└── resumes/
    ├── job_description.txt    # Job requirements
    ├── resume1.txt            # Sample resumes
    ├── resume2.txt
    └── resume3.txt
```

## 🔧 Configuration

### Adding Resumes

Place resume files in the `resumes/` folder:
- Supported formats: `.pdf`, `.docx`, `.txt`
- Files are automatically discovered and processed

### Modifying Job Description

Edit `resumes/job_description.txt` with your job requirements:
```
Looking for Python Developer.

Skills:
- Python
- Machine Learning
- Deep Learning
- SQL
- Data Analysis
- NLP
- Flask
```

## 📈 How It Works

1. **Resume Extraction**: Extracts text from various document formats
2. **Text Preprocessing**: 
   - Converts to lowercase
   - Tokenizes into words
   - Removes stopwords and punctuation
3. **TF-IDF Vectorization**: Converts text to numerical vectors
4. **Cosine Similarity**: Calculates similarity between job description and resumes
5. **Ranking**: Sorts results by match percentage
6. **Display**: Shows results with visual indicators

## 🎯 API Endpoints

- `GET /` - Home page with resume screening results

## 📝 Sample Output

```
Resume Name              Match Score    Status
resume1.txt             77.43%         ✓ Excellent Match
resume3.txt             71.78%         ✓ Excellent Match
resume2.txt             7.68%          ◯ Fair Match
```

## 🐛 Troubleshooting

### Issue: "No resumes found"
- Check if resume files are in the `resumes/` folder
- Ensure files have correct extensions (.pdf, .docx, .txt)

### Issue: "Job description not found"
- Create `resumes/job_description.txt` file

### Issue: NLTK data errors
- Run: `python -c "import nltk; nltk.download('punkt_tab'); nltk.download('stopwords')"`

## 🤝 Contributing

Contributions are welcome! Feel free to submit issues and enhancement requests.

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

**Jahnavi Medisetti**
- GitHub: [@MedisettiJahnavi](https://github.com/MedisettiJahnavi)

## 📞 Support

For issues or questions, please open an issue on GitHub or contact the author.

---

**Last Updated**: June 2026
**Status**: ✅ Fully Functional
