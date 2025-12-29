from transformers import pipeline
from rouge_score import rouge_scorer

# -------------------------------
# LOAD MODELS (only once)
# -------------------------------
classifier = pipeline(
    "zero-shot-classification",
    model="facebook/bart-large-mnli"
)

summarizer = pipeline(
    "summarization",
    model="facebook/bart-large-cnn"
)

# -------------------------------
# SAMPLE DOCUMENTS
# -------------------------------
documents = {
    "Invoice": """Invoice Number: 12345
Date: 25-12-2025
Bill To: ABC Company
Item: Web Development Service
Amount: $500
Thank you for your business.""",

    "Resume": """Name: John Doe
Skills: Python, Machine Learning, Data Analysis
Education: B.Tech Computer Science
Experience: 2 years Software Developer""",

    "Email": """Subject: Project Update
Hi Team,
The project is progressing as scheduled.
We will meet tomorrow to discuss milestones.
Regards,
Manager""",

    "Legal": """This agreement is made between Party A and Party B.
The parties agree to the following terms and conditions.
This contract shall be governed by law."""
}

# -------------------------------
# REFERENCE SUMMARIES (for ROUGE)
# -------------------------------
reference_summaries = {
    "Invoice": "Invoice containing billing details, invoice number, date and total amount.",
    "Resume": "Resume summarizing skills, education and work experience.",
    "Email": "Email message describing communication purpose and update.",
    "Legal": "Legal document outlining agreement terms and conditions."
}

# -------------------------------
# MENU
# -------------------------------
print("\n=== Intelligent Document Classification & Summarization ===\n")
print("Choose a document:")
print("1. Invoice")
print("2. Resume")
print("3. Email")
print("4. Legal Document")

choice = input("\nEnter choice (1-4): ")

doc_map = {
    "1": "Invoice",
    "2": "Resume",
    "3": "Email",
    "4": "Legal"
}

if choice not in doc_map:
    print("Invalid choice")
    exit()

document_type = doc_map[choice]
text = documents[document_type]

# -------------------------------
# DOCUMENT CLASSIFICATION
# -------------------------------
candidate_labels = ["Invoice", "Resume", "Email", "Legal"]

result = classifier(text, candidate_labels)
predicted_label = result["labels"][0]
confidence = result["scores"][0] * 100

# -------------------------------
# SUMMARIZATION
# -------------------------------
summary = summarizer(
    text,
    max_length=120,
    min_length=30,
    do_sample=False
)

summary_text = summary[0]["summary_text"]

# -------------------------------
# OUTPUT
# -------------------------------
print("\n==============================")
print(f"DOCUMENT TYPE: {predicted_label}")
print(f"CONFIDENCE: {confidence:.2f} %")

print("\nSUMMARY:\n", summary_text)

# -------------------------------
# ROUGE SCORE
# -------------------------------
scorer = rouge_scorer.RougeScorer(
    ["rouge1", "rouge2", "rougeL"],
    use_stemmer=True
)

reference = reference_summaries[predicted_label]
scores = scorer.score(reference, summary_text)

print("\nROUGE SCORES:")
print(f"ROUGE-1: {scores['rouge1'].fmeasure:.2f}")
print(f"ROUGE-2: {scores['rouge2'].fmeasure:.2f}")
print(f"ROUGE-L: {scores['rougeL'].fmeasure:.2f}")
print("==============================")


