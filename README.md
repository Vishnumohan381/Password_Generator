
# Python Password Generator

## Project Description
This is a mini Python-based project that generates secure random passwords based on the length entered by the user.

The program uses Python's secrets and string modules to generate passwords containing uppercase letters, lowercase letters, numbers, and special characters.

## Features
- Generates random passwords.
- Allows users to select password length.
- Includes uppercase letters (A-Z).
- Includes lowercase letters (a-z).
- Includes numbers (0-9).
- Includes special characters (@, #, $, %, etc.).
- Ensures at least one character from each category.
- Allows users to generate another password.
- Handles invalid user input.

## Technologies Used
- Python 3
- Visual Studio Code

## Python Modules Used

### 1. Secrets
Used to generate secure random characters for password generation.

### 2. String
Used to access predefined character groups such as letters, digits, and special characters.

## Python Concepts Used
- Variables
- Data Types
- Strings
- Lists
- Functions
- Parameters
- Return Statements
- For Loop
- While Loop
- If-Else Conditions
- Try-Except Exception Handling
- User Input
- Type Conversion
- String Methods
- List Methods

## How the Project Works
1. The program asks the user to enter a password length.
2. It checks whether the entered length is at least 4.
3. It selects one lowercase letter.
4. It selects one uppercase letter.
5. It selects one number.
6. It selects one special character.
7. It generates the remaining characters randomly.
8. It shuffles all selected characters.
9. It displays the generated password.
10. It asks whether the user wants to generate another password.

## How to Run the Project

1. Install Python on your computer.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run the following command:

python password_generator.py

## Sample Output

=== Python Password Generator ===

Enter password length (minimum 4): 12

Your generated password: G7@kP#92mL!x

Password length: 12

Contains lowercase, uppercase, digits and symbols.

Generate another password? (y/n): n

Thank you for using the Password Generator!

Note: The generated password will be different each time.

## Learning Outcomes
Through this project, I learned:
- How to use Python modules.
- How to generate secure random characters.
- How to use functions and loops.
- How to handle invalid user input.
- How to work with strings and lists.
- How to organize a Python project.

## Security Note
This project is created for Python learning and practice. Generated passwords are displayed in the terminal and are not saved to a file.

## Author
Python Beginner Project
