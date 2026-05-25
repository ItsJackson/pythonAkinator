import os
from openai import OpenAI


client = OpenAI(
    api_key="Enter API Key here"
)


def build_prompt(animal):
   system_prompt = f"You and the user are playing a game of guess the animal based on an already coded animal the animal is: {animal} The user will ask questions. When the user gets the animal correct you will respond: That is correct! Yay!... and the game will end."
   return system_prompt

def ask_chatgpt(question=str):
   completion = client.chat.completions.create(
      model="gpt-3.5-turbo",
      messages=[
         {"role": "system", "content": build_prompt(animal="elephant" ) },

         {
            "role": "user",
            "content": question
         }
      ]
   )
   print(completion.choices[0].message.content)
   



animal = "elephant"
print("Hello! Welcome to the game! You will ask the computerized opponent 20 questions to get their animal.");

for i in range(20):
    question = input("Ask a question: ")
    build_prompt(animal)
    ask_chatgpt(question)

    if "elephant" in question:
       
       break;
    













   

