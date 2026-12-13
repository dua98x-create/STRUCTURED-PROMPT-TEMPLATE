from langchain_core.output_parsers import PydanticOutputParser
from langchain_community.chat_models import ChatLlamaCpp
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List,Optional
#create schema like form then parser to remove mistake
model = ChatLlamaCpp(
    model_path=r"C:\Users\User\Downloads\tinyllama-1.1b-chat-v1.0.Q2_K.gguf",
    temperature=1,
    max_tokens=200,
    n_ctx=2048,
    verbose=False)
#NOW WE ARE MAKING SCHEMA LIKE FORM THING
class Movie(BaseModel):
    title:str
    director:str
    cast:list[str]
#parser is inside pydantic
parser=PydanticOutputParser(pydantic_object=Movie)#movie is schema
#creating prompt template
prompt=ChatPromptTemplate.from_messages([
        ("system", """
You are a professional movie information extraction assistant.

Your task is to extract movie information from the given paragraph.

Follow these instructions:

1. Identify the movie title.
2. Identify the director's name.
3. Provide a concise movie summary in 2-3 sentences.
4. Identify the movie genre.
5. Identify the main character.
6. Do not invent or assume information that is not provided.
7. If any information is missing, return null.
8. Follow the exact JSON format provided below.
9. Return valid JSON only.
10. Do not include markdown, explanations, or text outside JSON.

Output format:
{{
    "movie_title": "string",
    "director": ["string"],
    "summary": "string",
    "genre": ["string"],
    "main_character": "string"
}}
"""),

    ("human", "Extract movie information from this paragraph:\n{movie_paragraph}")
])

movie_paragraph=input("para")
final_prompt=chain.invoke({"movie_paragraph":movie_paragraph}
)
prompt = prompt.partial(
    format_instructions=parser.get_format_instructions()
)

response=model.invoke(final_prompt)
print(response.content)
