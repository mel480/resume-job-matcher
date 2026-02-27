
import re 
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity






def clean_text(text):
    text = text.lower()  # lowercase everything
    text = re.sub(r'[^a-z\s]', ' ', text)  # remove punctuation/numbers
    text = re.sub(r'\s+', ' ', text)  # remove extra spaces
    return text


with open("sample_resume.txt", "r", encoding="utf-8") as f:
    resume_text = f.read()
print("ORIGINAL:\n", resume_text[:300])

cleaned_resume = clean_text(resume_text)
print("\nCLEANED:\n", cleaned_resume[:300])


# read job description
with open("job.txt", "r", encoding="utf-8") as f:
    job_text = f.read()

cleaned_job = clean_text(job_text)

# vectorize + similarity
vectorizer = TfidfVectorizer(stop_words="english")
vectors = vectorizer.fit_transform([cleaned_resume, cleaned_job])

score = cosine_similarity(vectors[0], vectors[1])[0][0]
print(f"\nMATCH SCORE: {score*100:.2f}%")


feature_names = vectorizer.get_feature_names_out()

resume_vector = vectors[0].toarray()[0]
job_vector = vectors[1].toarray()[0]

# find matching keywords
matching_words = []
missing_words = []

for i in range(len(feature_names)):
    if job_vector[i] > 0 and resume_vector[i] > 0:
        matching_words.append(feature_names[i])
    elif job_vector[i] > 0 and resume_vector[i] == 0:
        missing_words.append(feature_names[i])

print("\nTOP MATCHING SKILLS:")
print(matching_words[:10])

print("\nMISSING SKILLS:")
print(missing_words[:10])

