import os 
from langchain_core.prompts import PromptTemplate
from langchain_openai   import ChatOpenAI

OPENAI_API_KEYS = os.getenv("OPENAI_API_KEYS_PROJECT2027")
llm = ChatOpenAI(model = "gpt-5.6-luna" , api_key = OPENAI_API_KEYS)

prompt_template = PromptTemplate.from_template(""" Suggest 10 restaurant names: 
                                                   cuisine : {cuisine},
                                                   style   : {style},
                                                   location : {location}
                                                   names to include :
                                                   -Attractive
                                                """
                                                )
cuisine_input = input("Enter the cuisine")
style_input   = input("Enter the style")
location_input = input("Enter the location")

human_msg = prompt_template.invoke({
                                        "cuisine" : cuisine_input,
                                        "style"   : style_input,
                                        "location": location_input      
                                    })

ai_msg = llm.invoke(human_msg)

print(ai_msg.content)
