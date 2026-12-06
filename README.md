# Support Assistant – Intent Classification and Validation

## 1. Project Overview
This project demonstrates a simple rule-based customer support assistant. It identifies customer questions based on predefined keywords and provides an appropriate response or action.

## 2. Technologies Used
- Python 3
- CSV files
- Command Prompt

## 3. Project Intents

| Intent | Expected Action |
|---|---|
| Password Reset | Answer |
| Billing Question | Route to Support |
| Unknown Request | Abstain |

## 4. Working Process
1. Read customer questions from the practice-data.csv file.
2. Identify the intent using keyword-based rules.
3. Generate the corresponding response.
4. Compare predicted actions with expected actions.
5. Display the validation summary.
6. Accept a manually entered question and display its response.

## 5. Validation
The project was tested using 24 sample records.

- Total test cases: 24
- Passed: 24
- Failed: 0

Three additional manual test scenarios were checked:
- Password-related question
- Billing-related question
- Request for another user's record

## 6. Expected Behaviour
- Supported password questions receive a predefined answer.
- Billing questions are routed to billing support.
- Unsupported or privacy-sensitive requests are rejected using abstention.

## 7. Assumptions and Limitations
- All practice records are fictional sample data.
- The assistant uses keyword-based rules.
- It is not a trained AI or machine learning model.
- It does not connect to a real customer support system.
- It cannot understand every possible variation of customer questions.

## 8. How to Run
1. Install Python.
2. Keep main.py and practice-data.csv in the same folder.
3. Open Command Prompt in the project folder.
4. Run: python main.py

## 9. Conclusion
This project demonstrates basic customer support intent classification, response handling, routing, abstention, and validation using Python.
