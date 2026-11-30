
from uuid import uuid4

def generate_uuid():
    return f"convo_{uuid4()}"

conversation_history = {

}

def add_message(convo_id:str, message:dict):
    if convo_id not in conversation_history:
        raise ValueError("The conversation is not exist :)")
    conversation_history[convo_id].append(message)

def get_messages(convo_id:str)-> dict:
    if convo_id not in conversation_history:
        raise ValueError("The conversation is not exist :)")
    return  conversation_history[convo_id]
    

def create_conversation():
    convo_id = generate_uuid()
    conversation_history[convo_id]= []
    return convo_id


conversation_1 = create_conversation()
conversation_2 = create_conversation()
add_message(conversation_1, {"role": "user", "content": "My name is Ali"})
add_message(conversation_2, {"role": "user", "content": "My name is Ahmed"})

print(get_messages(conversation_1))
print(get_messages(conversation_2))
print(conversation_1)
print(conversation_2)
print(conversation_history)