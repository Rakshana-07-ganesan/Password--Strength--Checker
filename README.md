# Password Strength Checker

## 1. Project Overview

The Password Strength Checker is a Python-based cybersecurity application designed to evaluate password strength based on predefined security criteria.

The application analyzes user-provided passwords by checking their length, uppercase and lowercase letters, numerical digits, and special characters. Based on the evaluation, it classifies passwords into three categories: Weak, Medium, and Strong.

The project aims to promote password security awareness and encourage users to create stronger passwords.

## 2. Objectives

- Evaluate password strength using predefined security conditions.
- Identify common password weaknesses.
- Validate password length and character combinations.
- Classify passwords based on the evaluation score.
- Provide suggestions to improve password security.

## 3. Key Features

- **Length Validation:** Checks whether the password contains at least eight characters.
- **Uppercase Validation:** Identifies the presence of uppercase letters.
- **Lowercase Validation:** Identifies the presence of lowercase letters.
- **Numeric Validation:** Checks for numerical digits.
- **Special Character Validation:** Detects special characters.
- **Strength Classification:** Categorizes passwords as Weak, Medium, or Strong.
- **Security Feedback:** Provides suggestions to improve password strength.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Visual Studio Code | Development environment |

## 5. Working Principle

The application evaluates the password using five security conditions:

1. Password length must be at least 8 characters.
2. Contains at least one uppercase letter.
3. Contains at least one lowercase letter.
4. Contains at least one numerical digit.
5. Contains at least one special character.

Each satisfied condition contributes one point to the evaluation score.

### Password Classification

| Score | Password Strength |
|---|---|
| 0–2 | Weak |
| 3–4 | Medium |
| 5 | Strong |

## 6. Installation and Execution

**Prerequisites:**
- Python 3.x
- Visual Studio Code (or any Python-supported IDE)

**Execution Steps:**

1. Clone or download this repository.
2. Open the project folder in Visual Studio Code.
3. Open the integrated terminal.
4. Execute the following command:

```bash
python task1.py
```

5. Enter a password when prompted.
6. View the password strength classification and feedback.

## 7. Sample Execution

**Input:**
```text
Enter your password: Hello@12345
```

**Output:**
```text
Password Strength:
Strong Password
Your password meets all five security conditions.
```

## 8. Learning Outcomes

Through this project, I gained practical experience in:

- Python programming fundamentals.
- Conditional statements and logical operators.
- String manipulation and character validation.
- Implementing password validation techniques.
- Understanding fundamental password security principles.

## 9. Project Structure

```text
Password-Strength-Checker/
│
├── task1.py
└── README.md
```

## 10. Conclusion

The Password Strength Checker demonstrates the application of Python programming concepts to a fundamental cybersecurity requirement.

This project provides a basic approach to evaluating password strength and highlights the importance of using appropriate character combinations and sufficient password length.

## Author

**Rakshana G**  
Cyber Security Intern  
VirtualWorks

---

*Developed as part of the 15-Day Cyber Security Internship Programme at VirtualWorks.*
