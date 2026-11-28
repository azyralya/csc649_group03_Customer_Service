
# StyleAssist Testing

This folder contains test cases and testing scripts for StyleAssist.

## Purpose

The purpose of testing is to evaluate whether StyleAssist
provides accurate and relevant answers to customer questions.

## Testing Categories

Testing and Evaluating Chatbot Performance guidelines.

| Testing Category | Test IDs | Number of Test Cases |
|---|---|---|
| Intent Accuracy Testing | TC01-TC02 | 2 |
| Response Relevance Testing | TC03-TC04 | 2 |
| Context Retention Testing | TC05-TC06 | 2 |
| Sentiment Analysis Testing | TC07-TC08 | 2 |
| Task Completion Rate Testing | TC09-TC10 | 2 |
| User Experience (UX) Testing | TC11 | 1 |
| **Total** | | **12** |

## Testing Areas

1. Product information
2. Clothing sizes and measurements
3. Product availability
4. Delivery and shipping
5. Payment methods
6. Returns and exchanges
7. Fashion recommendations
8. Unrelated or unsupported questions
9. Multi-turn conversations
10. Customer emotions and feedback
11. User interface and ease of use
12. Input validation

## Testing Files

| File | Description |
|---|---|
| README.md | Explains the testing objectives, procedures and evaluation methods. |
| test_questions.csv | Contains 12 test cases, user inputs, expected outputs and evaluation modes. |
| test_chatbot.py | Reads the CSV test cases, calls the chatbot backend, displays responses and supports Pass/Fail evaluation. |

## Testing Method

1. Prepare sample customer questions.
2. Define the expected output for each test case.
3. Execute the testing script or submit questions through the Streamlit interface.
4. Record the actual chatbot responses.
5. Compare actual outputs with expected outputs and the FAQ dataset where applicable.
6. Determine the Pass or Fail status.
7. Record testing observations and supporting screenshots.
8. Conduct UX peer evaluation.
9. Calculate the relevant evaluation metrics.
10. Identify weaknesses and possible improvements.

## How to Run the Testing Script

Ensure that the project dependencies are installed
and the Gemini API configuration is available.

Run the following command from the project root:

```bash
python tests/test_chatbot.py
```

The script displays the test ID, testing category,
user input, expected output and actual chatbot response.

The tester can select:

- P - Pass
- F - Fail
- S - Skip

The script also checks for empty responses and known
AI service unavailable messages.

At the end of execution, the script displays the
total test cases, passed cases, failed cases,
skipped cases and pass rate for evaluated cases.

## Testing Report

Detailed testing results, screenshots and observations
are documented in:

[StyleAssist System Testing Report](../docs/SYSTEM_TESTING_REPORT.md)

## Responsible Member

Azyra - Project Leader

## Status

The sample test cases and Python testing script
have been prepared.
