from google import genai

client = genai.Client()
chat_history = []
print("\nThe Chatbot is Now Ready to respond. Type End or Exit or Terminate or Bye to Exit the Chat. Have FUN!!")

user_msg = input("\nUser : ")

while user_msg.lower() not in ["bye","end","exit","terminate"] :
    chat_history.append("User :" + user_msg)
    response = client.models.generate_content(
        contents = user_msg,
        model = 'gemini-2.5-flash-lite',
    )
    chat_history.append("Chatbot :" + response.text)
    print("\nChatbot : ",response.text)
    user_msg = input("\nUser : ")

print("\n*********************\nGoodBye, Have a Nice Day!\n*********************\n")