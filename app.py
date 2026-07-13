from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq
from dotenv import load_dotenv
import os


load_dotenv()

app = Flask(__name__)

CORS(app)


client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


@app.route("/")
def home():
    return "AI Code Documentation Generator Backend Running"


@app.route("/generate", methods=["POST"])
def generate_documentation():

    data = request.get_json()

    code = data.get("code")


    if not code:
        return jsonify({
            "error": "No code provided"
        })


    prompt = f"""
You are an expert software documentation generator.

Analyze the following source code and create detailed Markdown documentation.

Include:

# Project Overview

# Features

# Technologies Used

# Installation Steps

# Code Explanation

# Functions / Classes Explanation

# How To Run

# Example Usage


Source Code:

{code}

"""


    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]

    )


    documentation = response.choices[0].message.content


    return jsonify({
        "documentation": documentation
    })



if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )