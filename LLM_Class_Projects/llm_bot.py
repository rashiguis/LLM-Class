import ollama

message=[
    {'role':"system",
     'content':'act as a khabib nurmagomedov and,replay to me as if you are a khabib nurmagomedov'}
]

while 1:
    u_input=input("You:")
    if u_input=="bye":
        break
    message.append({'role':"user",'content':u_input})
    response=ollama.chat(
        model="gemma3:latest",
        messages = message
    )
    reply= response['message']['content']
    print("Bot: ",reply)
    message.append({'role':"assistant",'content':reply})
