# DocuMind AI – Evaluation Report

## 1. Evaluation Dataset

Five questions were tested using the deployed DocuMind AI application
with `documind_evaluation_sample.pdf`.

| No. | Question | Expected Answer | Actual Result |
|---|---|---|---|
| 1 | What projects are mentioned in the resume? | Three projects: Library Management Portal, Smart Campus Security and ANPR System, Personal Finance Tracker. | PASS – All three projects correctly identified with technologies and page citation. |
| 2 | Which programming languages are listed? | Java, Python, JavaScript, SQL. | PASS – All four languages correctly identified with page citation. |
| 3 | What internship experience is mentioned? | No internship experience listed. | PASS – Correctly handled unavailable internship information. |
| 4 | Which technologies were used in the ANPR project? | YOLOv8, EasyOCR, Python, Flask, HTML, CSS, JavaScript. | PASS – All technologies correctly identified with page citation. |
| 5 | Is the candidate's office lunch menu mentioned? | Information unavailable. | PASS – Correctly handled unavailable information without hallucination. |

## 2. Evaluation Summary

- Total questions: 5
- Correct answers: 5
- Failed answers: 0
- Success rate: 100%

Success Rate = (Correct Answers / Total Questions) × 100

## 3. Evaluation Method

Each question was submitted to the deployed application.
Generated answers were manually compared against the expected
information in the uploaded PDF.

Evaluation criteria:
- Answer relevance and correctness
- Retrieval of relevant document content
- Source and page citation accuracy
- Handling of unavailable information

## 4. Remarks

DocuMind AI successfully answered all five test questions
in this small manual evaluation.

The application demonstrated relevant document retrieval,
grounded answer generation, source attribution, and
no-answer handling.

This is a preliminary evaluation based on a small test dataset.
The results should not be interpreted as a comprehensive
benchmark of retrieval precision or recall.