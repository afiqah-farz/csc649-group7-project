# CSC649 GROUP PROJECT - GROUP 7

## 1. Project Title
### InterviewCoach - Interview Assistant

InterviewCoach is a domain-specific chatbot designed to help candidates in preparing for IT job interviews. The chatbot provides interview questions, suggested answers and useful tips related to the interview process.

It can be challenging to prepare for an interview, particularly for those who are interviewing for their first job or for an IT related role. They might not be aware of the questions that may be asked or how to describe their skills and experiences.

Therefore, InterviewCoach was created to offer a simple method for users to practice answering interview questions and get ready for an actual interview.

## 2. Domain
This chatbot's domain is Human Resources (HR), with a focus on IT job interview preparation.

The chatbot aims to assist candidates who wish to practice frequently asked interview questions related to IT knowledge, technical skills, project experience, teamwork, and problem-solving.

## 3. Team Members

| No. | Name | GitHub Username | Role |
|---|---|---|---|
| 1 | Nurafiqah | @afiqah-farz | Project Leader |
| 2 | Umi | @UmiFatin | Frontend Developer |
| 3 | Famiza | @famizaamira | Backend Developer / Model Integrator |
| 4 | Arifah | @arifahnajmie | Domain Specialist |

## 4. How to Run
Follow these steps to set up and run InterviewCoach on local computer.

**All software below need to installed on laptop first(important):**

Python, Ollama, visual Studio Code, Live server extension (in Visual studio code). 

| Step | Description |
|---|---|
| **STEP 1: Clone the repository** | a) open command prompt (cmd) or VS code terminal and run: git clone https://github.com/afiqah-farz/csc649-group7-project.git
| | b) navigate to project folder: cd csc649-group7-project |
| **STEP 2: Create and activate virtual environment** | a) create virtual environtment: python -m venv venv |
| | b) activate (windows): venv\Scripts\activate |
| **STEP 3: Install package** | a) Install the required Python packages: pip install -r requirements.txt |
| **STEP 4: set up Ollama and model** | *Important: Make sure install Ollama first and run it* |
| | a) download the required AI Model: ollama pull qwen3.5:2b-q4_K_M|
| **STEP 5: start backend** | a) run command in terminal (vs code): uvicorn src.main:app --reload |
| | **FastAPI will run at: http://127.0.0.1:8000**|
| **Step 6: Open frontend** | a) open the project folder in Visual Studio Code. |
| | b) navigate to the app folder. |
| | c) open index.html. |
| | d) right-click and select Open with Live Server. |
| | e) the InterviewCoach interface will open in your web browser. |

## 5. System Architecture
![InterviewCoach System Architecture](docs/architecture.png)

InterviewCoach consists of a frontend, backend, custom dataset and an LLM accessed through the Ollama API. The frontend is the user interface where users can ask their questions and see the chatbot's answers. 

When a user enters a question, the backend first checks whether it matches a keyword in the custom dataset. If a match is found, the chatbot retrieves the answer directly from the dataset.

If no matching keyword is found, the system checks whether the question is related to the IT field or not. If it is an IT related question, the backend prepares a prompt and sends it to the Ollama API. The LLM then generates a response and returns it to the chatbot.

For questions outside the IT field, the chatbot displays an apology message. This helps keep InterviewCoach focused on IT interview preparation.

## 6. Dataset Description
The project uses a custom dataset containing interview questions and answers related to IT interview preparation.

The dataset is stored in CSV format and contains the following columns:
| Column | Description |
|---|---|
| Question | Interview question or IT-related question |
| Answer | Answer or explanation for the question |

The dataset contains 33 question-and-answer pairs covering topics such as:
- IT interview preparation
- Project experience
- Teamwork and deadlines
- Troubleshooting
- Basic IT knowledge
- Web development

The backend checks the user's question for matching keywords in the dataset. If a match is found, the chatbot retrieves the related answer. If no match is found, the system may use the Ollama API to generate an answer for an IT related question.

The dataset file is located at:
data/interview_it_questions.csv

## 7. Model Details
InterviewCoach uses the Ollama API to communicate with a Large Language Model (LLM). An LLM is an AI model that can process text prompts and produce responses based on the information provided. 

In this project, the LLM is used when a user's question does not match the custom dataset but is still related to IT. The backend prepares a prompt and sends it to the Ollama API. The model generates a response, which is then returned to the chatbot interface.

The model details are shown below:
| Component | Description |
|---|---|
| API | Ollama API |
| Model Type | Large languange model (LLM) |
| Model Name | Qwen 3.5 2B |

## 8. Limitations
1. Ollama runs only on the computer where it is installed, online users cannot use the AI-generated response feature unless a backend and Ollama model are hosted and connected.
2. The dataset only has 33 Q&A pairs, so some questions may have no suitable match answer.
3. Keyword matching may select the wrong answer and cannot detect questions it cannot detect.
4. Chat history and settings are saved in one browser only and local models can be slow.
5. The chatbot focuses on IT interview preparation and may not answer questions outside the field.
6. AI-generated responses may take longer because the language model runs locally and depends on the computer's processing capabilities.
   
## 9. GenAI use
Please refer here: 
| Student Name | KBG |
|---|---|
| Nurafiqah | [GenAI Usage - KBG (Nurafiqah)](docs/Perisytiharan_KBG_Nurafiqah.pdf)
| Umi | [GenAI Usage - KBG (Umi Fatin)](docs/Perisytiharan_KBG_UmiFatin.pdf)
| Famiza | [GenAI usage - KBG (famizaamira)](docs/Perisytiharan_KBG_NURFAMIZA(649).pdf)
| Arifah | [GenAI Usage - KBG (arifahnajmie)](docs/Perisytiharan_KBG_NurArifahNajmie.pdf)


## 10. Demo Video
[Link google drive](https://drive.google.com/drive/folders/1uAP6TgF4ol2Nok9jmKMiAvMMmfrDDF8U?usp=drive_link)
