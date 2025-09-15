
import requests
from bs4 import BeautifulSoup
import asyncio
from OpenAIService import OpenAIService
from pathlib import Path


URL = "https://xyz.ag3nts.org/"
HEADERS = {
    "accept": "text/html",
    "Content-Type": "application/x-www-form-urlencoded"
}
LOGIN = "tester"
PASSWORD = "574e112a"
ID = "human-question"
AI_MODEL = "gpt-4.1-nano"
ALLOWED_DOMAINS = [
    { "name": 'Wikipedia', "url": 'en.wikipedia.org', "scrappable": True },
]


def get_webpage(url, headers):
    resp = requests.get(url=url, headers=headers, timeout=10)
    resp.encoding = resp.apparent_encoding
    html = resp.text
    return html

def pars_html_to_get_question(html, html_id):
    soup = BeautifulSoup(html, "html.parser")
    question = soup.find(id=html_id)
    text = question.get_text(strip=True)
    clean_question = text.replace("Question:", "").strip()
    print(f"{clean_question}")
    return clean_question

def load_system_prompt() -> str:
    base_dir = Path(__file__).parent
    prompt_path = base_dir / "prompts" / "system_prompt.md"
    return prompt_path.read_text(encoding="utf-8").strip()


async def run_ai_question():
    service = OpenAIService()
    system_prompt = load_system_prompt()
    
    resp = await service.ai_question(
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Check {ALLOWED_DOMAINS} and answer: {user_question}"}
        ],
        model=AI_MODEL
    )
    return resp


def send_post_method(payload):
    response = requests.post(URL, headers=HEADERS, data=payload)
    print("Status code:", response.status_code)
    print("Response text:", response.text)


html = get_webpage(URL, HEADERS)
user_question = pars_html_to_get_question(html=html, html_id=ID)
answer = asyncio.run(run_ai_question())
print(answer.choices[0].message.content)


data = {
    "username": LOGIN,
    "password": PASSWORD,
    "answer": int(answer.choices[0].message.content)
}


send_post_method(data)
