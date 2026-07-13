from  langchain_core.tools import tool
from datetime import datetime

@tool
def get_weather(city:str)->str:
    """
        获取指定城市的实时天气信息

        Args:
            city: 城市名称，支持北京、上海、广州、深圳、杭州等
    """
    weather_database = {
        "北京": {"condition": "晴天", "temp": "15-25°C", "aqi": "优"},
        "上海": {"condition": "多云", "temp": "18-28°C", "aqi": "良"},
        "深圳": {"condition": "小雨", "temp": "22-30°C", "aqi": "优"},
        "杭州": {"condition": "阴天", "temp": "17-26°C", "aqi": "良"},
        "广州": {"condition": "晴天", "temp": "20-32°C", "aqi": "良"},
    }

    if city not in weather_database:
        return f"暂无{city}的天气数据，支持城市：北京、上海、深圳、杭州、广州"

    else:
        data = weather_database[city]
        return  f"""
                 {city} 天气预报
                 ━━━━━━━━━━━━━━━━
                 天气：{data['condition']}
                 温度：{data['temp']}
                 空气质量：{data['aqi']}
                 更新时间：{datetime.now().strftime("%H:%M")}
                 """.strip()

@tool
def calculator(expression:str)->str:
    """
       执行数学计算

       Args:
           expression: 数学表达式，如 "2+2"、"(10*5)+20"、"2**8"
    """
    try:
        # 安全检查
        allower_chars = set('0123456789+-*/().')
        if not(all(c in allower_chars for c in expression.replace('**',''))):
            return "表达式包含非法字符"

        result = eval(expression, {"__builtins__": {}}, {})

        if isinstance(result,float) and result.is_integer():
            result = int(result)

            return  f"计算结果：{expression} = {result}"

    except ZeroDivisionError:
        return "错误：除数不能为零"
    except Exception as e:
        return f"计算错误：{str(e)}"

@tool
def translate(text:str, target_language: str="英文")->str:
    """
        将中文文本翻译成其他语言（模拟）

        Args:
            text: 要翻译的中文文本
            target_language: 目标语言，支持"英文"、"日文"、"韩文"
    """
    translations = {
        "你好": {"英文": "Hello", "日文": "こんにちは", "韩文": "안녕하세요"},
        "谢谢": {"英文": "Thank you", "日文": "ありがとう", "韩文": "감사합니다"},
        "再见": {"英文": "Goodbye", "日文": "さようなら", "韩文": "안녕히 가세요"},
    }

    if text in translations.keys() and target_language in translations[text] .keys():
        result = translations[text][target_language]
        return f"翻译结果：'{text}' → [{target_language}] {result}"
    else:
        return f"暂不支持'{text}'的{target_language}翻译"

#主程序
import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import MemorySaver

load_dotenv()

api_key = os.getenv("DEEPSEEK_API_KEY")
base_url = os.getenv("DEEPSEEK_BASE_URL")

model = ChatOpenAI(model='deepseek-v4-pro',temperature=0.5,api_key=api_key,base_url=base_url,streaming=True)

# 创建记忆
memory = MemorySaver()

#配置会话
config = {"configurable":{"thread_id":"session_001"}}

# 系统提示词
SYSTEM_PROMPT = """
你是小智，一个全能智能助手。

你可以帮用户：
• 查询天气：查询中国主要城市的天气
• 数学计算：进行各种数学运算
• 文本翻译：将中文翻译成其他语言

工作原则：
1. 先理解用户意图，选择合适的工具
2. 如果不确定，可以询问用户
3. 回答简洁明了，有帮助
"""

# 创建 Agent
agent = create_agent(model=model, checkpointer=memory,system_prompt=SYSTEM_PROMPT,tools=[get_weather,calculator,translate])

while True:
    print("=" * 50)
    print("      小智 - 全能智能助手 v1.0")
    print("=" * 50)
    print("输入 'quit' 退出\n")
    user_input = input("please input the text:")
    if user_input.lower() in ['quit','退出','exit']:
        break

    else:
        result = agent.stream({"messages":[("user",user_input)]},config=config,stream_mode="messages")
        for chunk,datameta in result:
            print(chunk.content,end="",flush=True)
        print("\n")
        continue