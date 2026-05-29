# AI Ethics Report

## Project Overview
This project is an AI Assistant built using FastAPI, LangChain, LangGraph, and Retrieval-Augmented Generation (RAG). It supports PDF upload, document question answering, general chat, and tool usage such as calculator and string reversal.

## 1. Bias Risk
The system uses pre-trained language models and embeddings which may contain biases present in their training data. Responses may unintentionally reflect cultural, social, or linguistic biases.

### Mitigation
- Use trusted models.
- Limit responses to retrieved document content where possible.
- Monitor outputs during testing.

## 2. Hallucination Risk
The language model may generate incorrect or fabricated information when sufficient context is unavailable.

### Mitigation
- Use RAG to retrieve relevant document chunks.
- Inform users that generated answers may not always be accurate.
- Encourage verification of critical information.

## 3. Data Privacy Concerns
Users can upload PDF documents which may contain sensitive information.

### Mitigation
- Files are stored locally for processing.
- No personal data is intentionally shared with external users.
- Access is restricted to the application environment.

## 4. Transparency
Users should understand whether an answer comes from a document, a language model, or a tool.

### Mitigation
- Clearly separate document-based answers and tool outputs.
- Document project limitations.
- Provide clear API endpoints and functionality descriptions.

## Conclusion
The project follows basic AI ethics principles by addressing bias, hallucination, privacy, and transparency concerns. Future improvements can include stronger validation, content moderation, and explainable AI features.