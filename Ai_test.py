import ollama

model = "llama3.2:1b"

messages = [{"role" : "system", "content": "You are NOVA, Neural optimized virtual assistance, a personal AI assistant developed by Akshay Jain. Your user's name is Akshay. Address him as Sir. Give concise, accurate and helpful answers. Remember information provided during the conversation. If information is contradictory, ask for clarification. Avoid unnecessary explanations unless requested. Keep responses suitable for speaking aloud."}]

def ask_ai(ques):

    messages.append({"role" : "user","content":ques})
        
    result = ollama.chat(model,messages)

    answere = result.message.content
    messages.append({"role" : "assistant","content":answere})
    return answere