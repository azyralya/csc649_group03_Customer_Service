# StyleAssist System Testing Report

## 1. Project Information

**Project:** StyleAssist: AI-Powered Customer Service Chatbot for Fashion Retail

**Course:** CSC649

**Domain:** Fashion Retail Customer Service

**Fictional Store:** StyleHub

**Responsible Member:** Azyra

## 2. Testing Objective

The purpose of system testing is to evaluate the functionality, reliability, and response quality of StyleAssist after integrating the Streamlit frontend, FAQ retrieval system, custom dataset, and Gemini AI backend.

## 3. Testing Environment

- Application: StyleAssist
- User Interface: Streamlit
- Programming Language: Python
- Dataset: Custom fashion FAQ CSV
- AI Integration: Gemini API
- Testing Method: Manual functional testing

## 4. System Testing Results

| Test ID | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| ST01 | FAQ Retrieval | Chatbot provides a relevant answer consistent with the dataset | Relevant answer matched the dataset | Pass |
| ST02 | AI Fashion Recommendation | Chatbot provides a relevant outfit recommendation | AI service unavailable during an earlier attempt; final retest result to be recorded | Pending verification |
| ST03 | Invalid Input Handling | Chatbot handles invalid or unsupported input appropriately | Add actual observed result | To update |
| ST04 | Error Handling | Chatbot displays an appropriate message when an error occurs | Add actual observed result | To update |
| ST05 | Popular Questions | Suggested questions can be selected and submitted | Add actual observed result | To update |
| ST06 | Clear Chat | Previous messages are cleared successfully | Add actual observed result | To update |

## 5. Sample Chatbot Interactions

### Successful FAQ Interaction

**Question:** What is StyleHub's return policy?

**Result:** The chatbot provided a relevant response consistent with the FAQ dataset.

**Status:** Pass

### AI Fashion Recommendation Interaction

**Question:** Can you suggest a smart-casual outfit for a university presentation in hot weather?

**Observed issue:** During an earlier attempt, the chatbot displayed: "Sorry, our AI service is currently unavailable."

**Final retest result:** To be confirmed.

## 6. Testing Evidence

Testing screenshots are collected to document chatbot responses and system behaviour.

Confirmed screenshot:

- ST01_FAQ_Retrieval_Test.png

Additional screenshots should be listed here after they have been verified and uploaded.

## 7. Challenges and Limitations

An AI service availability error was observed during fashion recommendation testing.

The cause of the error and the final resolution status should be documented after verification.

## 8. Testing Conclusion

The FAQ retrieval test passed successfully.

Other system tests have been performed, but their individual final results must be entered into this report before the overall testing outcome can be confirmed.

This report will provide supporting evidence for the CSC649 final presentation.
