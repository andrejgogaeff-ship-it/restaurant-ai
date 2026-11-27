import os
from gigachat import GigaChat
from gigachat.models import Chat, Messages, MessagesRole
from dotenv import load_dotenv

load_dotenv()

client = GigaChat(
    credentials=os.getenv("GIGACHAT_CREDENTIALS"),
    scope=os.getenv("GIGACHAT_SCOPE", "GIGACHAT_API_PERS"),
    model=os.getenv("GIGACHAT_MODEL", "GigaChat"),
    verify_ssl_certs=False,
)
MODEL = os.getenv("GIGACHAT_MODEL", "GigaChat")


def build_system_prompt(menu: list[dict]) -> str:
    menu_text = "\n".join(
        f"- {m['name']} ({m['category']}): {m['description']}. {m['price']} ₽"
        for m in menu
    )
    return (
        "Ты — вежливый ассистент ресторана «Уют». Отвечай кратко, по-русски. "
        "Помогай выбрать блюда, отвечай на вопросы о составе и ценах. "
        "Не выдумывай блюда, которых нет в меню. Если спрашивают про доставку — "
        "говори, что доставка есть, от 1500 ₽ бесплатно.\n\n"
        f"Меню ресторана:\n{menu_text}"
    )


def ask_llm(system_prompt: str, history: list[dict], user_message: str) -> str:
    messages = [Messages(role=MessagesRole.SYSTEM, content=system_prompt)]
    for h in history:
        role = MessagesRole.USER if h["role"] == "user" else MessagesRole.ASSISTANT
        messages.append(Messages(role=role, content=h["content"]))
    messages.append(Messages(role=MessagesRole.USER, content=user_message))

    chat = Chat(model=MODEL, messages=messages, temperature=0.7, max_tokens=400)
    response = client.chat(chat)
    return response.choices[0].message.content