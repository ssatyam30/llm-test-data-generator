# llm-test-data-generator
LLM-powered test data generation for QA automation
# 🤖 LLM-Based Test Data Generator for QA Automation

This project demonstrates how **Large Language Models (LLMs)** can be
used to generate **intelligent test data** for API automation.

## 🚀 Why This Matters
Traditional test data is static and limited.
LLMs help discover:
- Edge cases
- Boundary values
- Invalid combinations

## 🧠 How It Works
1. QA-specific prompts are created dynamically
2. LLM generates structured test data
3. Output is validated and reused in automation frameworks

## 🔧 Use Cases
- API automation (PyTest, Robot Framework)
- Negative testing
- Boundary testing
- Faster regression cycles

## 🧪 Example
```python
generator.generate(
    api_name="User Registration",
    fields=["email", "password"]
)
