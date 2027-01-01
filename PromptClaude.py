import anthropic
import os
import instructor
from dotenv import load_dotenv
from GraphResponseModel import GraphResponseModel

load_dotenv()
api_key = os.getenv("ANTHROPIC_API_KEY")

claude = instructor.from_anthropic(anthropic.AsyncAnthropic(api_key=api_key), mode=instructor.Mode.ANTHROPIC_REASONING_TOOLS)

async def prompt_claude(chat_history: list[dict], image_byte_stream: str | None = None, extension_type: str | None = None, user_input: str | None = None) -> dict:
    
    MODEL = "claude-sonnet-5-6"
    MAX_TOKENS = 1096
    
    if not chat_history:
        
        chat_history.append(
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": f"image/{extension_type}",
                            "data": image_byte_stream
                        }
                    },
                    {
                        "type": "text",
                        "text": """I have provided you with an image from a user. It should be of a graph. If it is correctly assumed to be a graph
                                I want you to tell me what the graph is of. If it is not deemed to be a graph, say so to the user."""
                    }
                ]
            }    
        )
            
        response = await claude.messages.create(
            max_tokens=MAX_TOKENS,
            model=MODEL,
            messages=chat_history,
            response_model=GraphResponseModel
        )

        chat_history.append({"role": "assistant", "content": response.summary})

        print(response.summary)

        return response


    elif user_input:

        chat_history.append(
            {
                "role": "user",
                "content": user_input
            }
        )

        response = await claude.messages.create(
            max_tokens=MAX_TOKENS,
            model=MODEL,
            messages=chat_history,
            response_model=GraphResponseModel
        )

        chat_history.append({"role": "assistant", "content": response.summary})

        print(response.summary)

        return response