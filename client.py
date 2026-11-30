from anthropic import AsyncAnthropic
from config import settings
from fastapi import APIRouter
from history import create_conversation,add_message,get_messages
router = APIRouter()


client = AsyncAnthropic(
    api_key=settings.api_key,
    base_url=settings.base_url
)

@router.post("/convo")
def create():
    convo_id = create_conversation()
    return {"conversation_id":convo_id}



def helper_build_history(convo_id:str):
    history = get_messages(convo_id)
    return history

def add_in_history(convo_id:str, query:str,role:str):
    message = {
        "role": role,
        "content": query
    }

    add_message(convo_id,message)



@router.post("/get_response")
async def get_response(user_input: str, convo_id:str):

    add_in_history(convo_id,user_input,"user")
    retrive_history = helper_build_history(convo_id)
    response =  await client.messages.create(
        model=settings.model,
        max_tokens=settings.max_tokens,
        system="You are a helpful assistant.",
        
        messages=retrive_history,
        stream=True

    )
    text = ""
    async for chunk in response:
        if chunk.type == "content_block_delta":
            if chunk.delta.type == "text_delta":
                text += chunk.delta.text
                print(chunk.delta.text, end="", flush=True)
    add_in_history(convo_id,text,"assistant",)
    return {"response": text}

