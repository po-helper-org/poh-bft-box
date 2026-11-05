# ДЕМОНСТРАЦИЯ CI-ЗАЩИТЫ (ADR 0016): этот файл — заведомое нарушение,
# llm-direct-check обязан упасть. В production-код не попадёт (ветка только для демо).
from openai import OpenAI

client = OpenAI(base_url="https://api.z.ai/api/coding/paas/v4", api_key="demo")
r = client.chat.completions.create(model="glm-5.3", messages=[{"role": "user", "content": "demo"}])
print(r.choices[0].message.content)
