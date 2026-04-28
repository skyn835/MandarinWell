import json
import sqlite3
import random

# 1. 模拟 HSK 1-2 级词汇库 (实际项目中您可以从 CSV 或 Excel 导入)
# 为了演示，这里列出部分高频词汇
hsk_data = [
    # HSK 1
    {"level": 1, "word": "爱", "pinyin": "ài", "meaning": "to love"},
    {"level": 1, "word": "八", "pinyin": "bā", "meaning": "eight"},
    {"level": 1, "word": "爸爸", "pinyin": "bà ba", "meaning": "father (dad)"},
    {"level": 1, "word": "杯子", "pinyin": "bēi zi", "meaning": "cup/glass"},
    {"level": 1, "word": "北京", "pinyin": "Běi jīng", "meaning": "Beijing"},
    {"level": 1, "word": "本", "pinyin": "běn", "meaning": "book (measure word)"},
    {"level": 1, "word": "不", "pinyin": "bù", "meaning": "no / not"},
    {"level": 1, "word": "茶", "pinyin": "chá", "meaning": "tea"},
    {"level": 1, "word": "吃", "pinyin": "chī", "meaning": "to eat"},
    {"level": 1, "word": "车", "pinyin": "chē", "meaning": "car/vehicle"},
    {"level": 1, "word": "出口", "pinyin": "chū kǒu", "meaning": "exit"},
    {"level": 1, "word": "次", "pinyin": "cì", "meaning": "times (measure word)"},
    {"level": 1, "word": "打", "pinyin": "dǎ", "meaning": "to hit / to make call"},
    {"level": 1, "word": "大", "pinyin": "dà", "meaning": "big"},
    {"level": 1, "word": "的", "pinyin": "de", "meaning": "possessive particle"},
    {"level": 1, "word": "点", "pinyin": "diǎn", "meaning": "o'clock / point"},
    {"level": 1, "word": "电", "pinyin": "diàn", "meaning": "electricity"},
    {"level": 1, "word": "电脑", "pinyin": "diàn nǎo", "meaning": "computer"},
    {"level": 1, "word": "电视", "pinyin": "diàn shì", "meaning": "TV"},
    {"level": 1, "word": "东", "pinyin": "dōng", "meaning": "east"},
    # HSK 2
    {"level": 2, "word": "因为", "pinyin": "yīn wèi", "meaning": "because"},
    {"level": 2, "word": "所以", "pinyin": "suǒ yǐ", "meaning": "therefore / so"},
    {"level": 2, "word": "但是", "pinyin": "dàn shì", "meaning": "but / however"},
    {"level": 2, "word": "如果", "pinyin": "rú guǒ", "meaning": "if"},
    {"level": 2, "word": "或者", "pinyin": "huò zhě", "meaning": "or"},
    {"level": 2, "word": "还是", "pinyin": "hái shì", "meaning": "or (in questions)"},
    {"level": 2, "word": "虽然", "pinyin": "suī rán", "meaning": "although"},
    {"level": 2, "word": "可是", "pinyin": "kě shì", "meaning": "but / yet"},
    {"level": 2, "word": "分钟", "pinyin": "fēn zhōng", "meaning": "minute"},
    {"level": 2, "word": "小时", "pinyin": "xiǎo shí", "meaning": "hour"},
    {"level": 2, "word": "昨天", "pinyin": "zuó tiān", "meaning": "yesterday"},
    {"level": 2, "word": "今天", "pinyin": "jīn tiān", "meaning": "today"},
    {"level": 2, "word": "明天", "pinyin": "míng tiān", "meaning": "tomorrow"},
    {"level": 2, "word": "今年", "pinyin": "jīn nián", "meaning": "this year"},
    {"level": 2, "word": "去年", "pinyin": "qù nián", "meaning": "last year"},
    {"level": 2, "word": "高兴", "pinyin": "gāo xìng", "meaning": "happy"},
    {"level": 2, "word": "容易", "pinyin": "róng yì", "meaning": "easy"},
    {"level": 2, "word": "困难", "pinyin": "kùn nan", "meaning": "difficult"},
    {"level": 2, "word": "干净", "pinyin": "gān jìng", "meaning": "clean"},
    {"level": 2, "word": "漂亮", "pinyin": "piào liang", "meaning": "beautiful / pretty"}
]

def generate_sentences(word):
    """简单的例句生成器（实际项目中应由人工编写或使用更高级的AI生成）"""
    templates = [
        f"这是{word}。",
        f"我喜欢{word}。",
        f"这个{word}很贵。",
        f"你认识{word}吗？",
        f"我去买{word}。"
    ]
    return random.choice(templates)

def import_to_db():
    db_path = r'G:\Mandarinwell\database\mandarinwell.db'
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        count = 0
        for item in hsk_data:
            # 1. 插入词汇
            content_json = json.dumps({
                "word": item['word'],
                "pinyin": item['pinyin'],
                "meaning": item['meaning'],
                "level": item['level']
            }, ensure_ascii=False)
            
            cursor.execute("INSERT INTO learning_content (type, content) VALUES (?, ?)", 
                          ('vocabulary', content_json))
            
            # 2. 为每个词生成一个简单的例句（作为语法/句子练习）
            sentence = generate_sentences(item['word'])
            sentence_json = json.dumps({
                "sentence": sentence,
                "pinyin": item['pinyin'], # 简化处理，实际应标注整句拼音
                "translation": f"This is a sentence about {item['meaning']}.",
                "level": item['level']
            }, ensure_ascii=False)
            
            cursor.execute("INSERT INTO learning_content (type, content) VALUES (?, ?)", 
                          ('sentence', sentence_json))
            
            count += 1
            
        conn.commit()
        print(f"✅ 成功导入 {count} 个 HSK 词汇及其例句！")
        print(f"📊 数据库现在拥有 {count * 2} 条新记录。")
        
    except Exception as e:
        print(f"❌ 导入失败: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    print("🚀 开始导入 HSK 词汇库...")
    import_to_db()
