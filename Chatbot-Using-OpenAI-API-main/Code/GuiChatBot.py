# Importing Libraries
from flask import Flask, render_template, request
from BotDefinition import OpenAIBot  # Ensure this file and class are implemented correctly
import logging

# Configure Logging
logging.basicConfig(level=logging.DEBUG)

# Creating the Flask App
app = Flask(__name__)

# Importing Bot Definition
chatbot = OpenAIBot("gpt-4")  # Ensure this class is implemented and working

@app.route('/')
def index():
    """
    Render the main index page with the chat interface.
    """
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """
    Handle chat interactions with the chatbot.
    """
    try:
        # Get Prompt from User
        prompt = request.form.get('prompt', '')

        # Log the incoming request for debugging
        logging.debug(f"Received prompt: {prompt}")

        # Check for empty input
        if not prompt.strip():
            logging.warning("Empty prompt received.")
            return "Error: Empty prompt received", 400

        # User can stop the chat by sending 'END CHAT' as a Prompt
        if prompt.upper() == 'END CHAT':
            logging.info("Chat ended by the user.")
            return 'Chat has ended. Goodbye!', 200

        # Generate and Return the Response from ChatBot
        response = chatbot.generate_response(prompt)
        if not response:
            logging.error("Chatbot returned an empty response.")
            raise ValueError("Chatbot response is empty.")
        logging.debug(f"Chatbot response: {response}")
        return response, 200

    except Exception as e:
        logging.error(f"Error Generating Response: {e}")
        return "Error: Unable to generate a response.", 500

@app.route('/favicon.ico')
def favicon():
    """
    Handle favicon requests to avoid 404 errors.
    """
    return '', 204  # Return an empty response with status 204 (No Content)

if __name__ == '__main__':
    app.run(debug=True)
