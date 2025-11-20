#⚙️ Modify your main chatbot script (chatbot.py or chatbot_memory.py)

from 00_memory_manager import MemoryManager
from 01_summarizer import Summarizer

memory = MemoryManager()
summarizer = Summarizer()
MAX_SHORT_MEMORY = 12
MAX_HISTORY_BEFORE_SUMMARY = 40

🧠 When user sends a new message, add to short-term memory:
memory.add_message("user", user_input)



🤖 Build the final message list for the model
conversation_context = []

# 1. System prompt including long-term memory
conversation_context.append({
    "role": "system",
    "content": f"""
    You are a helpful AI assistant.

    Long-term memory: {memory.get_summary()}

    User profile: {memory.get_user_profile()}
    """
})

# 2. Recent 10–12 messages
for msg in memory.get_recent_history(MAX_SHORT_MEMORY):
    conversation_context.append(msg)

# 3. Then append the new user message
conversation_context.append({"role": "user", "content": user_input})



🧮 If memory is too large → summarize and compress

if len(memory.get_full_history()) > MAX_HISTORY_BEFORE_SUMMARY:
    print("Summarizing old messages...")
    old_messages = memory.get_full_history()[:-MAX_SHORT_MEMORY]
    new_summary = summarizer.summarize(old_messages)
    memory.update_summary(new_summary)

    # Keep only the recent short-term messages
    memory.memory["history"] = memory.get_recent_history(MAX_SHORT_MEMORY)
    memory._save()


💬 After model responds → save it to memory

assistant_reply = response.output_text
memory.add_message("assistant", assistant_reply)
