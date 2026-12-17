# Chatbot

My initial goal was to build a AI chatbot right from my terminal. Now done. 

It uses free Groq api plan using openAI as the messenger. Along the line, I noticed the AI chatbot can't remember its last chat history. I gave it memory. Now it can remember 10 last questions. The memory cuts off at 20 messages here to save token. You can change this to the number you want.

10 questions from you plus 10 answers from the model equal to 20 messages!

Also, I added the `readline` library to control how the arrow keys behave during user input. With it, you can use the arrow key to navigate back to your previous questions.

Many times I had a challenge remembering the exact words to make a request as designed by OpenAI. Most times, I go back  to their documentation to check. 



