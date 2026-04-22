from rag import get_rag_response

def generate_response(user_input):
    context = get_rag_response(user_input)
    return context