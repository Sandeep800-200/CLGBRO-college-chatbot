

import database

def get_chatbot_response(user_query):
    """
    Processes the user's query and returns a chatbot response.
    It now handles structured data responses for timetables and courses.

    Returns:
        A string for plain text answers, or a dictionary for structured data:
        e.g., {'type': 'timetable', 'data': [...]},
        e.g., {'type': 'courses', 'data': [...]}
    """
    user_query = user_query.lower().strip() 
    if "hello" in user_query or "hi" in user_query or "hey" in user_query:
        return "Hello there! How can I assist you today?"
    if "how are you" in user_query:
        return "I'm a chatbot, so I don't have feelings, but I'm ready to help you! How can I be of service?"
    if "thank you" in user_query or "thanks" in user_query:
        return "You're most welcome! Is there anything else I can help you with?"
    if "bye" in user_query or "goodbye" in user_query or "see you" in user_query:
        return "Goodbye! Have a great day!"
    if "your name" in user_query:
        return "I am your friendly university information bot."
    if "who are you" in user_query:
        return "I am an AI-powered University Information Chatbot designed to answer your queries about the university."

    query_words = user_query.split()

    db_result = database.get_chatbot_answer_by_keywords(query_words)

    if db_result:
        category = db_result['category']
        text_answer = db_result['answer']

        if category == 'timetable_general':
            timetable_data = database.get_timetable('B.Tech CSE 3rd Sem')
            if timetable_data:

                return {'type': 'timetable', 'header_text': text_answer, 'data': [dict(row) for row in timetable_data]}
            else:
                return "I couldn't find a timetable for B.Tech CSE 3rd Sem. Please ensure the data is available."

        elif category == 'courses_general':

            courses_data = database.get_courses('B.Tech CSE', '3rd Sem') 
            if courses_data:
  
                return {'type': 'courses', 'header_text': text_answer, 'data': [dict(row) for row in courses_data]}
            else:
                return "I couldn't find courses for B.Tech CSE 3rd Sem. Please ensure the data is available."
        else:
            return text_answer

    return "I'm sorry, I don't quite understand that. Could you please rephrase or ask about fees, courses, timetables, or deadlines?"