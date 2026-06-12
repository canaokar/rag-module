"""
Lab 06, Step 2: Context Formatting and Prompt Construction

Format retrieved chunks into a numbered context block with source attribution,
then build the full messages list for the LLM.
"""

# Sample data simulating retrieval results (use this for testing)
SAMPLE_CHUNKS = [
    {
        "content": "All new employees must complete identity verification before their start date. "
                   "Required documents include government-issued photo ID, proof of address "
                   "dated within three months, and a valid Social Security number or tax identification number.",
        "heading": "Employee Identity Verification",
        "doc_title": "Onboarding Procedures Guide v2.1",
        "score": 0.87
    },
    {
        "content": "Enhanced background checks are required for employees in senior leadership roles "
                   "and positions with access to sensitive data. Additional documentation and "
                   "HR director approval are mandatory.",
        "heading": "Enhanced Background Check Requirements",
        "doc_title": "Onboarding Procedures Guide v2.1",
        "score": 0.82
    },
    {
        "content": "Employee performance reviews must be conducted annually for all staff "
                   "and semi-annually for employees on performance improvement plans. Any changes in "
                   "employee conduct patterns must trigger an immediate review.",
        "heading": "Ongoing Monitoring",
        "doc_title": "Code of Conduct Handbook 2024",
        "score": 0.74
    }
]

SYSTEM_PROMPT = """You are PolicyChat, a company policy assistant.
Answer questions using ONLY the provided context from policy documents.
Always cite the source document title for each claim you make.
If the context does not contain enough information to answer, say so clearly.
Use professional, clear language appropriate for workplace policy guidance."""


def format_context(chunks):
    """
    Format a list of retrieved chunks into a numbered context string.

    Each entry should look like:
        [1] (Source: Onboarding Procedures Guide v2.1)
        Employee Identity Verification
        All new employees must complete identity verification ...

    Args:
        chunks: List of dicts with keys: content, heading, doc_title, score.

    Returns:
        A single formatted string with all chunks numbered.
    """
    # TODO: implement
    pass


def build_messages(query, chunks):
    """
    Build the full messages list for the LLM call.

    The messages list should contain:
    1. A system message with SYSTEM_PROMPT.
    2. A user message that includes the formatted context followed by the query.

    The user message format should be:
        Context:
        <formatted_context>

        Question: <query>

    Args:
        query: The user's question.
        chunks: List of retrieved chunk dicts.

    Returns:
        List of message dicts: [{"role": "system", "content": ...}, {"role": "user", "content": ...}]
    """
    # TODO: implement
    pass


if __name__ == "__main__":
    query = "What documents are needed during onboarding?"

    context_str = format_context(SAMPLE_CHUNKS)
    print("=== Formatted Context ===")
    print(context_str)

    messages = build_messages(query, SAMPLE_CHUNKS)
    print("\n=== Messages Structure ===")
    for msg in messages:
        print(f"\n[{msg['role'].upper()}]")
        print(msg["content"][:300])
        if len(msg["content"]) > 300:
            print("...")
