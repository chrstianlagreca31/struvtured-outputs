from openai import OpenAI
from pydantic import BaseModel
from dotenv import load_dotenv
import os

# Carica variabili dal file .env
load_dotenv()

client = OpenAI(
    api_key=os.getenv("")
)


# ESEMPIO 1 


class MathReasoning(BaseModel):

    class Step(BaseModel):
        explanation: str
        output: str

    steps: list[Step]
    final_answer: str


print("\n" + "=" * 50)
print("ESEMPIO 1 - MATH TUTOR")
print("=" * 50)

response = client.responses.parse(
    model="gpt-4.1",
    input="Risolvi l'equazione 8x + 7 = -23",
    text_format=MathReasoning
)

result = response.output_parsed

print("\nPASSAGGI:\n")

for i, step in enumerate(result.steps, start=1):
    print(f"Step {i}")
    print("Spiegazione:", step.explanation)
    print("Output:", step.output)
    print()

print("RISPOSTA FINALE:")
print(result.final_answer)


# ESEMPIO 2 


class Concept(BaseModel):
    title: str
    description: str


class ArticleSummary(BaseModel):
    invented_year: int
    summary: str
    inventors: list[str]
    description: str
    concepts: list[Concept]


article = """
Artificial Intelligence is a branch of computer science.
The field was officially introduced during the Dartmouth Conference in 1956.
John McCarthy is considered one of the founders of Artificial Intelligence.
AI enables machines to perform tasks that typically require human intelligence.
Machine Learning is one of the most important concepts in AI.
"""

print("\n" + "=" * 50)
print("ESEMPIO 2 - ARTICLE SUMMARY")
print("=" * 50)

response = client.responses.parse(
    model="gpt-4.1",
    input=f"Analizza e riassumi il seguente testo:\n\n{article}",
    text_format=ArticleSummary
)

summary = response.output_parsed

print("\nANNO:")
print(summary.invented_year)

print("\nINVENTORI:")
for inventor in summary.inventors:
    print("-", inventor)

print("\nRIASSUNTO:")
print(summary.summary)

print("\nDESCRIZIONE:")
print(summary.description)

print("\nCONCETTI PRINCIPALI:")

for concept in summary.concepts:
    print(f"\n• {concept.title}")
    print(concept.description)