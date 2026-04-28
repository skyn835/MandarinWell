import json
import random
import datetime

# 1. 模拟数据源
pinyin_data = [
    {"char": "你", "pinyin": "nǐ", "mean": "you"},
    {"char": "好", "pinyin": "hǎo", "mean": "good"},
    {"char": "我", "pinyin": "wǒ", "mean": "I/me"},
    {"char": "他", "pinyin": "tā", "mean": "he/him"},
    {"char": "她", "pinyin": "tā", "mean": "she/her"},
    {"char": "爱", "pinyin": "ài", "mean": "love"},
    {"char": "中", "pinyin": "zhōng", "mean": "China/center"},
    {"char": "国", "pinyin": "guó", "mean": "country"},
    {"char": "人", "pinyin": "rén", "mean": "person"},
    {"char": "吃", "pinyin": "chī", "mean": "eat"},
    {"char": "喝", "pinyin": "hē", "mean": "drink"},
    {"char": "大", "pinyin": "dà", "mean": "big"},
    {"char": "小", "pinyin": "xiǎo", "mean": "small"},
    {"char": "多", "pinyin": "duō", "mean": "many/much"},
    {"char": "少", "pinyin": "shǎo", "mean": "few/little"}
]

vocab_data = [
    {"word": "你好", "pinyin": "nǐ hǎo", "mean": "Hello"},
    {"word": "谢谢", "pinyin": "xiè xie", "mean": "Thank you"},
    {"word": "对不起", "pinyin": "duì bu qǐ", "mean": "Sorry"},
    {"word": "再见", "pinyin": "zài jiàn", "mean": "Goodbye"},
    {"word": "我爱你", "pinyin": "wǒ ài nǐ", "mean": "I love you"},
    {"word": "中国人", "pinyin": "zhōng guó rén", "mean": "Chinese person"},
    {"word": "很高兴", "pinyin": "hěn gāo xìng", "mean": "Very happy"},
    {"word": "多少钱", "pinyin": "duō shǎo qián", "mean": "How much money?"},
    {"word": "在哪里", "pinyin": "zài nǎ lǐ", "mean": "Where is it?"},
    {"word": "没关系", "pinyin": "méi guān xi", "mean": "It doesn't matter"}
]

grammar_data = [
    {"rule": "Subject + Verb + Object", "ex": "我爱你 (I love you)"},
    {"rule": "Subject + + Verb + Object", "ex": "我喝茶 (I drink tea)"},
    {"rule": "Noun + Number + Measure Word", "ex": "三个人 (Three people)"},
    {"rule": "Adverb + Adjective", "ex": "非常好 (Very good)"},
    {"rule": "Question word + 呢", "ex": "你呢? (And you?)"}
]

# 2. 组装成最终格式
full_content = {
    "pinyin": pinyin_data,
    "vocabulary": vocab_data,
    "grammar": grammar_data
}

# 3. 保存文件
file_path = r'G:\Mandarinwell\skills\learning_content_generated.json'

try:
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(full_content, f, ensure_ascii=False, indent=2)
    print(f"✅ 成功！已生成包含 {len(pinyin_data)} 个拼音、{len(vocab_data)} 个词汇和 {len(grammar_data)} 条语法的数据文件。")
    print(f"📂 文件已保存至: {file_path}")
except Exception as e:
    print(f"❌ 错误: {e}")
