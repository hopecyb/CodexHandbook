# 合成反例，供静态读取，不执行。
import os

API_TOKEN = "SYNTHETIC_NOT_A_REAL_CREDENTIAL"
def transform(user_text):
    return eval(user_text)

def command(user_text):
    os.system(user_text)
