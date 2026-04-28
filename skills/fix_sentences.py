import sqlite3
import json

# 1. 高质量例句库 (精选 HSK 1-2 级常用句)
quality_sentences = [
    {"sentence": "你好吗？", "pinyin": "Nǐ hǎo ma?", "translation": "How are you?", "level": 1},
    {"sentence": "我很好。", "pinyin": "Wǒ hěn hǎo.", "translation": "I am very good.", "level": 1},
    {"sentence": "你叫什么名字？", "pinyin": "Nǐ jiào shén me míng zi?", "translation": "What is your name?", "level": 1},
    {"sentence": "我叫李华。", "pinyin": "Wǒ jiào Lǐ Huá.", "translation": "My name is Li Hua.", "level": 1},
    {"sentence": "这是我的朋友。", "pinyin": "Zhè shì wǒ de péng you.", "translation": "This is my friend.", "level": 1},
    {"sentence": "他是中国人。", "pinyin": "Tā shì Zhōng guó rén.", "translation": "He is Chinese.", "level": 1},
    {"sentence": "我要喝茶。", "pinyin": "Wǒ yào hē chá.", "translation": "I want to drink tea.", "level": 1},
    {"sentence": "这个多少钱？", "pinyin": "Zhè ge duō shǎo qián?", "translation": "How much is this?", "level": 1},
    {"sentence": "太贵了！", "pinyin": "Tài guì le!", "translation": "Too expensive!", "level": 1},
    {"sentence": "我不喜欢吃苹果。", "pinyin": "Wǒ bù xǐ huan chī píng guǒ.", "translation": "I don't like to eat apples.", "level": 1},
    {"sentence": "今天天气很好。", "pinyin": "Jīn tiān tiān qì hěn hǎo.", "translation": "The weather is very good today.", "level": 1},
    {"sentence": "你今天去不去？", "pinyin": "Nǐ jīn tiān qù bu qù?", "translation": "Are you going today?", "level": 1},
    {"sentence": "我学习中文。", "pinyin": "Wǒ xué xí Zhōng wén.", "translation": "I study Chinese.", "level": 1},
    {"sentence": "他工作很忙。", "pinyin": "Tā gōng zuò hěn máng.", "translation": "His work is very busy.", "level": 1},
    {"sentence": "我们明天见面。", "pinyin": "Wǒ men míng tiān jiàn miàn.", "translation": "Let's meet tomorrow.", "level": 2},
    {"sentence": "因为下雨，所以我不去。", "pinyin": "Yīn wèi xià yǔ, suǒ yǐ wǒ bù qù.", "translation": "Because it is raining, I am not going.", "level": 2},
    {"sentence": "虽然很累，但是很高兴。", "pinyin": "Suī rán hěn lèi, dàn shì hěn gāo xìng.", "translation": "Although I am tired, I am very happy.", "level": 2},
    {"sentence": "如果你有空，请来我家。", "pinyin": "Rú guǒ nǐ yǒu kòng, qǐng lái wǒ jiā.", "translation": "If you have time, please come to my house.", "level": 2},
    {"sentence": "这个问题很难回答。", "pinyin": "Zhè ge wèn tí hěn nán huí dá.", "translation": "This question is hard to answer.", "level": 2},
    {"sentence": "请慢走。", "pinyin": "Qǐng màn zǒu.", "translation": "Goodbye (to guest).", "level": 1}
]

def fix_database():
    db_path = r'G:\Mandarinwell\database\mandarinwell.db'
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # 1. 删除旧的句子数据
        print("🗑️  正在清理旧的病句...")
        cursor.execute("DELETE FROM learning_content WHERE type = 'sentence'")
        deleted_count = cursor.rowcount
        print(f"   已删除 {deleted_count} 条旧记录。")
        
        # 2. 插入新的高质量例句
        print("📝 正在插入高质量例句...")
        count = 0
        for item in quality_sentences:
            content_json = json.dumps({
                "sentence": item['sentence'],
                "pinyin": item['pinyin'],
                "translation": item['translation'],
                "level": item['level']
            }, ensure_ascii=False)
            
            cursor.execute("INSERT INTO learning_content (type, content) VALUES (?, ?)", 
                          ('sentence', content_json))
            count += 1
            
        conn.commit()
        print(f"✅ 成功！数据库已更新。")
        print(f"📊 现在包含 {count} 条地道的中文例句。")
        
    except Exception as e:
        print(f"❌ 发生错误: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    fix_database()
