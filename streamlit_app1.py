from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st

col1, col2 = st.columns([1, 3])
with col1:
    topic= st.text_input(label="Enter a topic of your choice",width=1500)
    btn=st.button(label="Get Top  10 books")
with col2:
    if btn:
        llm = OllamaLLM(model="llama3:latest", temperature=0.5)
        template = """Please provide a simple list of ten well-known
                books that center around the theme of {theme}.
                Do not include book description"""

        book_name_prompt = PromptTemplate(input_variables=['theme'], template=template)
        output_parser = StrOutputParser()
        chain_main = book_name_prompt | llm | output_parser
        result = chain_main.invoke(topic)
        st.write(result)

        llm_chain_1 = OllamaLLM(model="llama3:latest", temperature=0.5)
        book_summary_prompt_template = PromptTemplate(
            input_variables=["book_names_list"],
            template=
            """Please take any one book from the books list {book_names_list}.
                Mention the book title.
                Please provide a comprehensive summary of the book,in three sections
                and each section with three summary points""")

        parser = StrOutputParser()

        chain = book_name_prompt | llm | output_parser | book_summary_prompt_template | llm_chain_1 | parser

        #result_chain = chain.invoke({"theme": result})
        st.write(chain.invoke({"theme": result}))
