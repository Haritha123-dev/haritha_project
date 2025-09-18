from flask import Flask, request, render_template, jsonify
import joblib
from utils.parser import extract_text
from utils.preprocess import preprocess_text, extract_skills

app = Flask(__name__)

# Load your trained model
model = joblib.load('model/jobfit_model.joblib')

# Simple skill list for dropdown (extend as needed)
SKILL_LIST = ["python", "java", "sql", "flask", "django",
              "tensorflow", "pytorch", "aws", "excel"]

@app.route('/')
def index():
    return render_template('index.html', skills_list=SKILL_LIST)

@app.route('/predict', methods=['POST'])
def predict():
    jd_text = request.form['jd']
    chosen_skills = request.form.getlist('skills')
    resume_file = request.files['resume']

    resume_text = extract_text(resume_file)
    jd_clean = preprocess_text(jd_text)
    resume_clean = preprocess_text(resume_text)

    # Model similarity (replace with your own similarity code)
    similarity = model.similarity(jd_clean, resume_clean)

    found_skills = extract_skills(resume_text)
    skill_match = len(set(found_skills) & set(chosen_skills)) / max(1, len(chosen_skills))

    final_score = 0.7 * similarity + 0.3 * skill_match
    return jsonify({
        "job_fit_percent": round(final_score * 100, 2),
        "skills_matched": list(set(found_skills) & set(chosen_skills))
    })

if __name__ == '__main__':
    app.run(debug=True)
