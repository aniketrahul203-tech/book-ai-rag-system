import requests

def ask_ai(prompt):
    try:
        response = requests.post(
            "http://127.0.0.1:1234/v1/chat/completions",
            json={
                "model": "phi-3.1-mini-4k-instruct",
                "messages": [
                    {"role": "system", "content": "You are a helpful book assistant."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.7
            }
        )

        data = response.json()

        # ✅ safer extraction
        if "choices" in data:
            return data["choices"][0]["message"]["content"]
        else:
            return str(data)

    except Exception as e:
        print("LM Studio Error:", e)
        return "Local AI error"
