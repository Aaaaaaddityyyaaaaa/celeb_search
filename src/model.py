from langchain_groq import ChatGroq
import os 
import yaml
import dotenv

dotenv.load_dotenv()


GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def get_model() :
  with open("config.yml" ,'r') as f :
    config = yaml.safe_load(f)
  llm = ChatGroq(
    api_key=GROQ_API_KEY, 
    model=config["model"] , temperature=config["temperature"])
  return llm



