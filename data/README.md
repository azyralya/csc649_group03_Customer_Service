# StyleAssist Dataset

This folder contains the custom FAQ dataset for StyleAssist,
an AI-powered customer service chatbot developed for StyleHub,
a fictional online fashion retailer.

## Dataset Information

- Filename: `fashion_faq.csv`
- Format: CSV
- Total records: 40 question-and-answer pairs
- Columns: `Question`, `Answer`
- Language: English
- Domain: Fashion Retail Customer Service

## Dataset Topics

The dataset covers:

1. Product information and clothing sizes
2. Product availability
3. Orders and checkout
4. Delivery and shipping
5. Payment methods
6. Returns, exchanges and refunds
7. Discounts and promotions
8. Customer support

## Data Sources and Preparation

The custom FAQ dataset was developed by the Domain Specialist
with assistance from ChatGPT to generate sample customer
service questions and answers relevant to the fashion
retail domain.

The dataset was prepared for StyleHub, a fictional online
fashion retailer created for this academic project.

The generated questions and answers were organised into
a CSV file containing 40 question-and-answer pairs
in English.

## Dataset Usage

The dataset provides predefined customer service answers
for StyleAssist's FAQ retrieval functionality.

The backend uses TF-IDF vectorization and cosine similarity
to identify relevant FAQ answers based on customer questions.

When the similarity score meets the threshold of 0.25,
the corresponding FAQ answer is returned.

If no suitable FAQ match is found, the chatbot uses
Google Gemini to generate a response.

## Generative AI Usage

ChatGPT was used to assist in generating the custom
fashion retail FAQ questions and answers.

## Limitations

- The dataset contains only 40 question-and-answer pairs.
- The dataset may not cover every possible customer enquiry.
- The store policies and services are fictional examples.
- The dataset does not represent verified policies of
  a real fashion retail company.

## Responsible Member

Siti Norhaida Azmina binti Mohd Yunus

GitHub username: haidaazmina

Role: Domain Specialist

## Status

The custom FAQ dataset has been created and integrated
with the StyleAssist backend.
