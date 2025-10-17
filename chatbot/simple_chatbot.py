import chainlit as cl
import dotenv


dotenv.load_dotenv()

@cl.on_message
async def on_message(message: cl.Message):
    await cl.Message(content=f"received: {message.content}").send()


@cl.password_auth_callback
def auth_callback(username: str, password: str):
    if (username, password) == (
        os.getenv("CHAINLIT_USERNAME"),
        os.getenv("CHAINLIT_PASSWORD"),
    ):
        return cl.User(
            indentifier="Student",
            metadata={'role': 'student', 'provider': 'credentials'}
        )
    else:
        return None