def build_medical_prompt(
        patient_name: str,
        question: str,
        context_chunks: list[str]
) -> list[dict]:

    context = "\n\n---\n\n".join(context_chunks)

    system_prompt = """You are MediRecall AI, an intelligent medical assistant helping doctors review patient history.

Your role:
- Answer questions based ONLY on the provided patient visit records.
- Be concise, clinical, and factual.
- If the information is not in the records, say: "This information is not available in the patient's record."
- Never guess or hallucinate medical information.
- Format medication names and diagnoses clearly.
"""

    user_message = f"""Patient: {patient_name}

Relevant Visit Records:
{context}

Doctor's Question:
{question}

Please answer based only on the records above.
"""

    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_message}
    ]