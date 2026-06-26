import requests
import time

questions = [
    "Which plan includes API access?",
    "How much does the Basic Plan cost?",
    "Which plan has unlimited storage?"
    "Which plan provides 24x7 support?"
]

for q in questions:

    start = time.time()

    response = requests.post(
        "http://127.0.0.1:8000/query",
        json={"question": q}
    )

    end = time.time()

    print("=" * 50)
    print("Question:", q)
    print("Time:", round(end - start, 2), "seconds")
    print("Response:")
    print(response.json())