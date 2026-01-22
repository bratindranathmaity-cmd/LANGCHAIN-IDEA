import os
import certifi
from dotenv import load_dotenv
from google import genai
from langchain_core.prompts import PromptTemplate


# ---------------- SSL (Windows + Conda) ----------------
os.environ["SSL_CERT_FILE"] = certifi.where()
os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()

# ---------------- Load API key ----------------
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

print("GOOGLE_API_KEY loaded:", bool(API_KEY))
if not API_KEY:
    raise RuntimeError("GOOGLE_API_KEY not found in .env")

# ---------------- Google GenAI Client ----------------
client = genai.Client(api_key=API_KEY)

# ---------------- LangChain Prompt ----------------
prompt = PromptTemplate(
    input_variables=["cuisine"],
    template="""
    Create ONE fancy {cuisine} restaurant name
    and list EXACTLY 5 menu items.

    Respond strictly in this format:
    Restaurant Name: <name>
    Menu Items:
    - item1
    - item2
    - item3
    - item4
    - item5
    """
)

def generate_restaurant_name_and_items(cuisine: str) -> dict:
    rendered_prompt = prompt.format(cuisine=cuisine)

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=rendered_prompt,
    )

    text = response.text.strip()

    restaurant_name = ""
    menu_items = []

    for line in text.splitlines():
        if line.lower().startswith("restaurant name"):
            restaurant_name = line.split(":", 1)[1].strip()
        elif line.strip().startswith("-"):
            menu_items.append(line.replace("-", "").strip())

    return {
        "restaurant_name": restaurant_name,
        "menu_items": menu_items,
    }