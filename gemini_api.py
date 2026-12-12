# Leonard Lemes Ferreira
# CIS 117 - Final Project
# This file communicates with the Gemini API.

from google import genai
import json

def ask_gemini(api_key, prompt):
    

    """Sends a prompt to the Gemini API and returns the response as python data."""
    
    client = genai.Client(api_key=api_key)
    
    response = client.models.generate_content(
        model = "gemini-3.8-flash",
        contents = prompt,
        config = {"response_mime_type" : "application/json"}
    )
    
    return json.loads(response.text)

def generate_vocabulary (api_key, language, topic):
    """Generate 10 vocabulary words based on a language and topic."""
    
    prompt = f"""
    
    generate 10 vocabulary words in {language}
    related to the topic {topic}.
    
    return a JSON list of dictionaries.
    
    each dictionary must contain:
    word: the vocabulary word
    translation: its English translation
    sentence: an example sentence in {language} 
    sentence_translation: the English translation of the sentence
    
    return exactly 10 dictionaries. """
    
    vocabulary = ask_gemini(api_key, prompt)
    
    if not isinstance(vocabulary, list) or len(vocabulary) != 10:
        raise ValueError ("Expected 10 vocabulary words.")
    
    for word in vocabulary:
        for key in ["word", "translation", "sentence", "sentence_translation"]:
            if key not in word:
                raise ValueError("incomplete vocabulary response.")
            
    return vocabulary

def generate_quiz(api_key, language, vocabulary):
    """ Generate five multiple-choice questions from the vocabulary."""
    
    prompt = f"""
    
    Create 5 multiple-choice questions for an English speaker learning {language}.
    
    Use only the following vocabulary:
    {json.dumps(vocabulary, ensure_ascii=False)}
    
    Return a JSON list of dictionaries.
    
    Each dictionary must contain:
    question: the question
    options: a list of 4 possible answers
    answer: the correct answer, exactly matching one option
    
    Return exactly 5 questions. """
    
    questions = ask_gemini(api_key, prompt)
    
    if  not isinstance(questions, list) or len(questions) != 5:
        raise ValueError("Expected 5 quiz questions.")
    
    for question in questions:
        if len(question["options"]) != 4:
            raise ValueError("Expected 4 answer options")
    
        if question ["answer"] not in question ["options"]:
            raise ValueError("Invalid correct answer.")
        
    return questions
        
    
    
   