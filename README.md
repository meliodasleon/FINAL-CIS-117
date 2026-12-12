
# Wordology
*A world of words awaits.*

Leonard Ferreira  
CIS 117 - Final Project

## Description

Wordology is an application that I developed using Python with the purpose of helping people learn new vocabulary in different languages.

The application uses the Gemini API to generate 10 vocabulary words based on the language and topic selected by the user. Each word comes with its English translation and an example of how it can be used in a sentence.

Once the user feels comfortable with the vocabulary, they can take a quiz to test their knowledge. All the vocabulary and quiz results are saved in a SQLite database, so the user can go back and review previous lessons.

## How to Use

1. Enter your Gemini API key.
2. Enter the language you would like to learn.
3. Enter a topic of your choice.
4. Generate the vocabulary.
5. Take the quiz to test what you learned.
6. Access the history to review previous results.

## Technologies Used

- Python
- Gemini API
- SQLite
- Tkinter
- ttkbootstrap
- JSON

## Project Files

- `main.py`: Responsible for the graphical interface and user interaction.
- `gemini_api.py`: Responsible for communicating with Gemini and generating vocabulary and quizzes.
- `database.py`: Responsible for saving and retrieving information from the database.
- `requirements.txt`: Contains the libraries required to run the application.


The application requires a Gemini API key, which can be obtained at:
https://aistudio.google.com/apikey

## Video Demonstration

[Watch the Wordology demonstration on YouTube](https://youtu.be/RnzxqydS0Cg)

