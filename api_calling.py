import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

#loading environment variables
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

#initializing a client
client = genai.Client(api_key=api_key)

# contents = []
# if text:
#     contents.append(text)
# if images:
#     contents.extend(images)   
# contents.append(prompt)


def finding_issue(text, images):
    prompt = """Find the code error issues from the given text file and images of the code given by the user.
    Don't show the solution only the code error problem. Give with appropriate markdown to differentiate
    between different section."""

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[text, images, prompt]
    )
    return response.text


def give_hints(text, images):
    prompt = """Identify the problem then give hints on how to solve the error here on the image and understand
      the text. Dont give the full code solution. Give with appropriate markdown to differentiate
        between different section."""
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[text, images, prompt]
    )
    return response.text

def give_full_code(text, images):
    prompt = """Give the full code solution from the text and images. then give explanation of the solve code.
      Give with appropriate markdown to differentiate between different section."""
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[text, images, prompt]
    )
    return response.text