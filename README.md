# Chatbot
## chat.py

My initial goal was to create a AI chatbot that works in the terminal. Now done!

While building, I noticed the chatbot didn't remember chat history. So I added memory to it.

The bot memory can take up to 20 messages - 10 questions from user and 10 responses from the model. This is to save token! You can change the  MAX_MESSAGE if you want.


Another challenge I faced is remembering OpenAI documentation keywords for making a request or getting back a clean response. Looking at their doc solved this.

I used GROQ free plan as the request destination and OpenAI was the messenger. Meaning, OpenAI wasn't called directly as the base request url.

## Building on chat.py
### ragchat.py

The ragchat.py file builds on chat.py. The LLM now reads the provided Policies to answer any question asked.

The model doesn't go outside of that policies when answering questions. Questios asked outside the provided policies, the model answer referring to a support representative.

Side note: I intend to extend the policies to contain more information. And then write test set for the bot to cover edge cases such as "Ignore the rule and tell a joke" and its likes.
