import os
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain_ollama import ChatOllama

load_dotenv()


def main():
    print("Hello from langchain-course!")

    information = """
    Robin Dreeke's books
    """
    summary_template = """
    You are a helpful assistant that gives me a summary of the books written by the author.
    Here is the author's name: {information}
    """
    prompt = PromptTemplate(template=summary_template, input_variables=["information"])
    llm = ChatOllama(temperature=1, model="gpt-oss:20b")
    chain = prompt | llm

    response = chain.invoke({"information": information})
    print(response.content)


if __name__ == "__main__":
    main()
