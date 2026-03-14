import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.model import get_model
import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_classic.chains.sequential import SequentialChain



llm= get_model()

first_prompt = PromptTemplate(input_variables=["name"] , template="Can you find information about the celeb {name}")
header = st.header("Celebrity Search")

output_parser = StrOutputParser()

chain = first_prompt|llm|output_parser


import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.model import get_model
import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_classic.chains.sequential import SequentialChain
from langchain_core.runnables import RunnableParallel


llm= get_model()

bio_prompt = PromptTemplate(
    input_variables=["name"],
    template="Give a short biography of the celebrity {name}"
)

dob_prompt = PromptTemplate(
    input_variables=["name"],
    template="Tell me the date of birth of the celebrity {name}"
)

famous_prompt = PromptTemplate(
    input_variables=["name"],
    template="What is {name} most famous for?"
)

bio_chain = bio_prompt | llm | output_parser
dob_chain = dob_prompt | llm | output_parser
famous_chain = famous_prompt | llm | output_parser


celebrity_chain = RunnableParallel(
    biography=bio_chain,
    date_of_birth=dob_chain,
    famous_for=famous_chain )





search = st.text_input("search celebrity")



if search:
    result = celebrity_chain.invoke({"name": search})
    st.text_area("Result", value=result, height=700)