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
| FT01 | FAQ question | Chatbot provides a relevant answer consistent response to a customer service question | A relevant FAQ response was received | Pass |
| FT02 | AI Fashion Recommendation | Chatbot provides a relevant outfit recommendation | A fashion recommendation was received without errors | Pass |
| FT03 | Popular Questions | Clicking a suggested question automatically submits it | The selected question was submitted and answered | Pass |
| FT04 | Repeated question selection | A previously selected popular question can be selected again | The question was submitted again successfully | Pass |
| FT05 | Welcome message restoration |The original welcome message reappears after clearing the chat | The welcome message was restored | Pass |
| FT06 | Clear Chat | Previous messages disappear when Clear Chat is clicked | Previous messages were removed | Pass |
| FT07 | Chat after clearing | Users can start a new conversation after clearing the chat | New questions were answered and the chat could be cleared again | Pass |
| FT08 | Frontend interface | The chatbot interface, sidebar and theme display correctly | All interface elements displayed correctly | Pass |

## 5. Testing Evidence

Confirmed screenshot:
<img width="940" height="439" alt="image" src="https://github.com/user-attachments/assets/8ae2c86a-354a-46ff-bcc8-5db6e0c4e1fb" />
The figure shows the main interface of StyleAssist, developed using Streamlit. It includes the welcome message, popular suggested questions, sidebar navigation and Pastel Baby Blue theme.

<img width="940" height="428" alt="image" src="https://github.com/user-attachments/assets/f0bd4070-f328-4e23-9fbd-c403ef20f11d" />
The figure shows a customer asking about StyleHub's return policy through the Streamlit chat interface. StyleAssist processes the question using the integrated chatbot backend and displays the response in the conversation.

<img width="940" height="427" alt="image" src="https://github.com/user-attachments/assets/90318417-8855-444a-a9af-c59ae80a32fd" />
The figure shows StyleAssist responding to a user's request for an outfit recommendation for a university presentation. The chatbot provides fashion-related suggestions through the Streamlit interface, demonstrating its ability to handle customer enquiries beyond basic store information.


## 6. Testing Summary

A total of eight frontend functional test cases were completed. All eight tests passed successfully. The results show that the Streamlit interface, chatbot interaction, popular-question functionality and Clear Chat feature operated as expected.

The fashion recommendation test confirmed that the chatbot returned a relevant response, although the test did not independently verify whether the response came from FAQ retrieval or Gemini AI.


## 7. Conclusion

The StyleAssist frontend passed all recorded functional tests after integration into the main project branch. The interface is functioning as expected based on the tested scenarios.
