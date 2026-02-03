from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama 
import os


load_dotenv()
print(f"Project: {os.getenv('LANGSMITH_PROJECT')}") 
print("=" * 50)
print("Environment Variables Check:")
print("=" * 50)
for key in ['LANGSMITH_TRACING', 'LANGSMITH_API_KEY', 'LANGSMITH_PROJECT', 'LANGSMITH_ENDPOINT']:
    value = os.getenv(key)
    if key == 'LANGSMITH_API_KEY':
        value = value[:20] + "..." if value else None
    print(f"{key}: {value}")
print("=" * 50)


def main():
    print("Hello from langchain-course!")
    information =  """
    Senior QA Automation Engineer with 12+ years of experience in software testing, automation, and quality assurance across web and mobile applications. Adept in manual and automated testing, specializing in regression, smoke, stress, and backend testing. Proficient in designing and maintaining test automation frameworks, ensuring efficiency and reliability in Agile and Waterfall environments. Skilled in API testing, database validation, and CI/CD integration, driving seamless software deployment.
    Programming Languages: Java, Python, TypeScript
    Test Automation: Selenium, Appium (iOS & Android), Playwright, Cucumber, Gherkin, TestNG
    API & Backend Testing: Postman, Rest Assured, JDBC, SQL
    DevOps & CI/CD: Jenkins, Azure DevOps, Docker, Bitbucket, GitHub
    Cloud & Virtualization: Azure, BrowserStack, SauceLabs
    Agile & Test Management: Jira, Xray, TestRail
    Passionate about continuous learning and innovation, currently expanding expertise in Docker and containerization to enhance test automation scalability. Committed to delivering high-quality, robust, and scalable test solutions that ensure software excellence
    DevOps & CI/CD: Jenkins, Azure DevOps, Docker, Bitbucket, GitHub
    Cloud & Virtualization: Azure, BrowserStack, SauceLabs
    Agile & Test Management: Jira, Xray, TestRail
    Passionate about continuous learning and innovation, currently expanding expertise in Docker and containerization to enhance test automation scalability. Committed to delivering high-quality, robust, and scalable test solutions that ensure software excellence
    """

    summary_template = """
    given the information {information} about a person I want to create:
    1. A short summary
    2. two interesting facts about them
    """

    summary_prompt = PromptTemplate(input_variables=["information"], template=summary_template)
    llm = ChatOpenAI(temperature=0, model="gpt-5")
    #llm = ChatOllama(temperature=0, model="gemma3:270m")
    chain = summary_prompt | llm
    response = chain.invoke(input={"information": information})
    print(response.content)


if __name__ == "__main__":
    main()