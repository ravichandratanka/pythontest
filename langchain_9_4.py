import os 
from langchain_core.prompts import PromptTemplate
from langchain_openai  import ChatOpenAI

OPENAI_API_KEYS = os.getenv("OPENAI_API_KEYS_PROJECT2027")
llm = ChatOpenAI(model = "gpt-5.6-luna", api_key = OPENAI_API_KEYS)

prompt_template = PromptTemplate.from_template("""Generate {count} interview questions in 
                                   {technology} for a {level} candidate
                                   For every questions.
                                   -Give the questions
                                   -Give a simple answer
                                """
                                )

count_input = input("Enter the number of questions")
technology_input = input("Enter the technology")
level_input = input("Enter the level")

human_msg = prompt_template.invoke(
{
    "count" : count_input,
    "technology" : technology_input,
    "level" : level_input
}
)

ai_msg = llm.invoke(human_msg)

print(ai_msg.content)