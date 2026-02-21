from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq


load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile")

response = llm.invoke("What's the meaning of life?")
print(response.content)