# 不应命中规则的合成对照。
import os

API_TOKEN = os.environ.get("API_TOKEN")
EXAMPLE_SECRET = "YOUR_API_KEY"
def transform(text):
    return text.upper()
