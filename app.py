from flask import Flask,render_template,request,redirect
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os
from langchain_openai import ChatOpenAI
import markdown

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

llm = ChatOpenAI(
    api_key = api_key,
    base_url = "https://api.groq.com/openai/v1",
    model = "llama-3.3-70b-versatile",
    temperature = 0.1,
    max_tokens = 1024
)

def ask_fn(query):
    prompt = f"Anwer this query in detail,not much strched to unncessary information,bt shrt crisp,and meaningful - {query}"
    response = llm.invoke([prompt])
    
    return response.content

def summary_fn(email):
    prompt = f"I have attached a email text with this prompt,summarize the email aligned to standard format - {email}"
    response = llm.invoke([prompt])
    
    return response.content

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask",methods=["GET","POST"])
def ask():
    query = request.form["query"]
    response = ask_fn(query=query)
    formatted_response = markdown.markdown(response)
    return render_template("index.html",response=formatted_response)

@app.route("/summarize",methods=["POST","GET"])
def summarize():
    email = request.form["email"]
    response = summary_fn(email)
    formatted_response = markdown.markdown(response)
    return render_template("index.html",summary=formatted_response)

if __name__ == "__main__":
    app.run(debug=True)