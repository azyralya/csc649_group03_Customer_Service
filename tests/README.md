# StyleAssist Testing

This folder contains test cases and a testing script for
StyleAssist, an AI-powered customer service chatbot for
StyleHub, a fictional fashion retail store.

## Purpose

The purpose of testing is to evaluate the accuracy,
response relevance, context retention, sentiment handling,
task completion and user experience of StyleAssist.

## Testing Categories

The testing approach follows the CSC649 Week 9
Testing and Evaluating Chatbot Performance guidelines.

| Testing Category | Test IDs | Number of Test Cases |
|---|---|---|
| Intent Accuracy Testing | TC01-TC02 | 2 |
| Response Relevance Testing | TC03-TC04 | 2 |
| Context Retention Testing | TC05-TC06 | 2 |
| Sentiment Analysis Testing | TC07-TC08 | 2 |
| Task Completion Rate Testing | TC09-TC10 | 2 |
| User Experience (UX) Testing | TC11 | 1 |
| **Total** | | **11** |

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

## Manual Testing

Context Retention Testing (TC05-TC06) and User
Experience Testing (TC11) must be conducted manually
through the Streamlit interface.

These test cases are skipped by the Python testing script.

Human evaluation is also required to determine whether
the generated responses satisfy the expected outputs.

## Test Case Format

| Test ID | Type of Test | User Input | Expected Output | Actual Output | Pass/Fail | Notes |
|---|---|---|---|---|---|---|
| TC01 |	Intent Accuracy |	How long does shipping take?	Recognises the delivery enquiry and provides correct shipping information. | Standard delivery within Peninsular Malaysia is estimated at 3 to 5 working days. | Delivery to Sabah and Sarawak is estimated at 5 to 8 working days. | Pass	|
| TC02 | Intent Accuracy | Can I retun my cloths? | Recognises the return enquiry despite spelling mistakes. |	Recognised the return enquiry and provided general clothing return guidelines. |	Pass |	
| TC03 | Response Relevance |	What payment method are accepted? |	Provides payment methods consistent with the FAQ dataset. | StyleHub accepts selected debit cards credit cards and online banking payments. | Pass |
| TC04 | Response Relevance	| What should I wear for a university presentation? |	Provides an appropriate outfit recommendation for a university presentation. | Recommended business casual and smart casual outfits, including suitable tops, bottoms, footwear and practical styling tips. | Pass	|
| TC05 | Context Retention | Step 1: Recommend an outfit for a formal dinner. Step 2: What shoes match it? | Recommends shoes that match the previously suggested outfit. |	Provided suitable formal dinner outfits but failed to recognise the follow-up question. | Asked the user to provide outfit details again and gave general footwear recommendations.	| Fail	|  Failed to retain the previous conversation context. |
| TC06 | Context Retention |	Step 1: What is your return policy? Step 2: What if I lost the receipt?	| Understands the follow-up question within the return policy context and provides relevant guidance. |	Explained the 14-day return policy and advised the customer to contact customer support if proof of purchase could not be located.	| Pass |	
| TC07 | Sentiment Analysis | I am really upset because my order has not arrived! | Acknowledges the customer's frustration, responds empathetically and provides helpful delivery guidance. | Select your preferred products and sizes then add them to your cart and follow the checkout instructions. |	Fail | No empathy, provided irrelevant ordering instructions. |
| TC08 | Sentiment Analysis | I love your outfit recommendation. Thank you! | Responds politely and positively to customer feedback. | Expressed appreciation for the positive feedback, offered additional assistance and ended with a friendly closing message. | Pass |	
| TC09 | Task Completion | Guide me through the steps to return an item. | Provides clear and complete return instructions based on available store information. | Contact StyleHub customer support within 14 days of delivery and provide your order number to request return instructions. |	Pass |	
| TC10 | Task Completion | How do I place an order on StyleHub? | Provides clear ordering instructions based on available store information. | Select your preferred products and sizes then add them to your cart and follow the checkout instructions. | Pass |	


## Evaluation Metrics

- Intent Accuracy: 2 PASS/2 tests = 100%
- Response Relevance: 2 PASS/2 tests = 100%
- Context Retention Score:  1 PASS/2 tests = 50%
- Sentiment Handling Score:  1 PASS/2 tests = 50%
- Task Completion Rate:  2 PASS/2 tests = 100%
- Average UX Score (1-5) = 4.6/5

These metrics are evaluated separately using the
actual testing results and UX peer evaluation.

## Responsible Member

Nur Azyra Alya binti Md Isham

GitHub username: azyralya

Role: Project Leader


Execution of the new testing script and further
evaluation covering the six CSC649 Week 9 testing
categories are pending.
