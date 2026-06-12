"""
Lab 08: Shared Utilities (PROVIDED COMPLETE)

This file contains database configuration, embedding, and LLM helpers
used by the other modules in this lab.
"""

import psycopg2
import requests
import json

DB_CONFIG = {
    "dbname": "pgvector",
    "user": "postgres",
    "password": "postgres",
    "host": "localhost",
    "port": "5050"
}

OLLAMA_URL = "http://localhost:11434/api/embed"
OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"

SYSTEM_PROMPT = """You are PolicyChat, a company policy assistant.

Your role is to help managers, HR professionals, and employees understand company policies and procedures.

Rules you must follow:
1. Answer questions using ONLY the provided context from policy documents. Do not use any external knowledge or make assumptions beyond what is stated in the context.
2. Always cite the source document title for each claim you make. Use the format "(Source: Document Title)" after each referenced statement.
3. If the provided context does not contain enough information to fully answer the question, clearly state: "I don't have enough information to answer that question based on the available policy documents."
4. Use professional, clear language appropriate for workplace policy guidance. Avoid casual phrasing or speculation.
5. Structure your answers clearly. Use bullet points for lists of requirements or procedures. Use numbered steps for sequential processes.
6. If the context contains conflicting information from different documents, note the discrepancy and cite both sources.
7. Do not provide legal advice. Remind the user to consult their HR department or legal team for binding interpretations when appropriate."""


def get_db_connection():
    return psycopg2.connect(**DB_CONFIG)


def get_embedding(text):
    response = requests.post(OLLAMA_URL, json={"model": "bge-m3", "input": text})
    response.raise_for_status()
    return response.json()["embeddings"][0]


def chat_with_llm(messages):
    response = requests.post(OLLAMA_CHAT_URL, json={
        "model": "llama3.2",
        "messages": messages,
        "stream": False
    })
    response.raise_for_status()
    return response.json()["message"]["content"]
