from openai import OpenAI
from dotenv import load_dotenv
import gradio as gr

load_dotenv(override=True)

# Create an instance of the OpenAI class
openai = OpenAI()

def chat_with_ai(user_question):
    """Send a question to the AI and get a response."""
    messages = [
        {"role": "system", "content": "You are a helpful assistant. Provide clear and concise responses."},
        {"role": "user", "content": user_question}
    ]
    
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )
    
    return response.choices[0].message.content

# Create the Gradio interface
demo = gr.Interface(
    fn=chat_with_ai,
    inputs=gr.Textbox(label="Ask a question", placeholder="Enter your question here..."),
    outputs=gr.Textbox(label="AI Response"),
    title="OpenAI Chat Assistant",
    description="Ask the AI any question and get a response"
)

if __name__ == "__main__":
    demo.launch()