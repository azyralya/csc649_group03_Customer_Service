
# StyleAssist Project Documentation

This folder contains supporting documentation for the CSC649
StyleAssist chatbot project.

## Project Information

Project Title:
StyleAssist: AI-Powered Customer Service Chatbot for Fashion Retail

Domain:
Customer Service - Fashion Retail

Fictional Store:
StyleHub

## Documentation

### 1. System Architecture

StyleAssist uses a hybrid chatbot architecture that
combines FAQ retrieval with generative AI to provide
fashion retail customer service responses.

The system consists of a Streamlit frontend, a Python
backend, a custom FAQ dataset, an FAQ retrieval module
and Google Gemini API integration.

<img width="971" height="491" alt="image" src="https://github.com/user-attachments/assets/1fea6a2f-2847-4b99-b013-eaa11d865fd8" />

### Architecture Components

| Component | Description |
|---|---|
| Streamlit Frontend | Provides the chatbot interface and displays customer questions and responses. |
| Python Backend | Coordinates FAQ retrieval and Gemini API integration. |
| Custom FAQ Dataset | Contains 40 fashion retail question-and-answer pairs. |
| FAQ Retrieval System | Uses TF-IDF vectorization and cosine similarity to identify relevant FAQ answers. |
| Google Gemini API | Generates responses when no suitable FAQ answer is found. |

### System Workflow
1. The customer enters a question through the Streamlit interface.
2. The question is passed to the Python chatbot backend.
3. The FAQ retrieval system compares the question with the custom dataset.
4. TF-IDF vectorization and cosine similarity are used to calculate the similarity score.
5. If the similarity score meets the threshold of 0.25, the relevant FAQ answer is returned.
6. Otherwise, the question is passed to Google Gemini to generate a response.
7. The response is displayed through the Streamlit chat interface.

### 2. Meeting Notes

This section records the group's project coordination,
development progress, decisions and follow-up actions
throughout the StyleAssist project.

### Meeting 1 - Project Planning and Task Distribution

- Date: 7/11/2026
- Platform: Google Meet
- Attendees: Azyra, Khadijah, Haida, Saiyidah

#### Discussion and Decisions

- Selected Fashion Retail Customer Service as the
  project domain.
- Established StyleAssist as the project title.
- Selected StyleHub as the fictional fashion retailer.
- Distributed responsibilities among the four members.
- Selected GitHub for project collaboration.

#### Action Items

- Azyra: Create the repository and manage project tasks.
- Khadijah: Develop the chatbot frontend.
- Saiyidah: Develop the backend and AI integration.
- Haida: Prepare the custom fashion FAQ dataset.

### Meeting 2 - Repository Setup and System Design

- Date: 11/11/2026
- Platform: Google Meet
- Attendees: Azyra, Khadijah, Haida, Saiyidah

#### Discussion and Decisions

- Established the project repository structure.
- Organised project tasks using GitHub Issues.
- Created a GitHub Project board to track progress.
- Selected Python and Streamlit for development.
- Selected Google Gemini for generative AI integration.
- Used feature branches and pull requests for collaboration.

#### Action Items

- Complete the assigned development tasks.
- Review teammates' pull requests before merging.
- Maintain individual GitHub contributions.

### Meeting 3 - Frontend, Backend and Dataset Development

- Date: 21/11/2026
- Platform: Google Meet
- Attendees: Azyra, Khadijah, Haida, Saiyidah

#### Project Progress

- Khadijah developed the Streamlit chatbot interface.
- Saiyidah developed the FAQ retrieval and Gemini
  integration modules.
- Haida prepared 40 fashion retail FAQ question-and-answer
  pairs with assistance from ChatGPT.
- Azyra coordinated project progress and documentation.

#### Action Items

- Integrate the custom dataset with the backend.
- Connect the frontend to the chatbot backend.
- Verify the functionality of the integrated system.

### Meeting 4 - System Integration and Functional Testing

- Date: 23/11/2026
- Platform: Google Meet
- Attendees: Azyra, Khadijah, Haida, Saiyidah

#### Project Progress

- Integrated the Streamlit frontend with the Python backend.
- Integrated FAQ retrieval with the Gemini API fallback.
- Implemented popular questions and Clear Chat functionality.
- Completed eight recorded frontend functional tests.
- Recorded eight passing results for the tested scenarios.
- Included system screenshots in the testing report.

#### Action Items

- Prepare additional chatbot evaluation test cases.
- Evaluate response quality and context retention.
- Document system limitations and testing results.

### Meeting 5 - Final Documentation and Submission Preparation

- Date: 28/11/2026
- Platform: Google Meet
- Attendees: Azyra, Khadijah, Haida, Saiyidah

#### Project Progress

- Updated the main project README.
- Updated the backend and dataset documentation.
- Prepared additional chatbot test cases and a testing script.
- Added the system architecture diagram.
- Continued reviewing the repository documentation.

### Collaboration Summary

The group uses GitHub Issues, a Project board, feature
branches, commits and pull requests to coordinate
development activities.

Team members contribute according to their assigned
roles and review each other's changes before merging
them into the main branch.

### 3. Presentation Materials

- [Final presentation slides (PDF)](https://drive.google.com/file/d/12hshNDmTO1XSCvXa6LHscyWvnP6vJCDa/view?usp=sharing)
- [Chatbot demonstration video link](https://drive.google.com/file/d/1P9HRDmVEMzOWLdTjwyeYRJOKp4Vf56rQ/view?usp=sharing)

## System Screenshots

Confirmed screenshot:
<img width="940" height="439" alt="image" src="https://github.com/user-attachments/assets/8ae2c86a-354a-46ff-bcc8-5db6e0c4e1fb" />
The figure shows the main interface of StyleAssist, developed using Streamlit. It includes the welcome message, popular suggested questions, sidebar navigation and Pastel Baby Blue theme.

<img width="940" height="428" alt="image" src="https://github.com/user-attachments/assets/f0bd4070-f328-4e23-9fbd-c403ef20f11d" />
The figure shows a customer asking about StyleHub's return policy through the Streamlit chat interface. StyleAssist processes the question using the integrated chatbot backend and displays the response in the conversation.

<img width="940" height="427" alt="image" src="https://github.com/user-attachments/assets/90318417-8855-444a-a9af-c59ae80a32fd" />
The figure shows StyleAssist responding to a user's request for an outfit recommendation for a university presentation. The chatbot provides fashion-related suggestions through the Streamlit interface, demonstrating its ability to handle customer enquiries beyond basic store information.

The screenshots demonstrate:

- The main StyleAssist chatbot interface.
- Customer service responses.
- Fashion recommendation responses.
