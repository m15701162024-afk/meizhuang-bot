"""
美妆选题推送系统 - 选题生成模块
"""
import random
from datetime import datetime
from config import HOT_KEYWORDS, CONTENT_TEMPLATES, ACCOUNT_POSITIONING


class TopicGenerator:
    def __init__(self):
        self.keywords = HOT_KEYWORDS
        self.templates = CONTENT_TEMPLATES
    
    def get_daily_topics(self, count=5):
        """生成每日选题推荐"""
        topics = []
        
        # 选题类型分布
        topic_types = [
            ("痛点解决", 2),
            ("产品测评", 1),
            ("科普干货", 1),
            ("教程分享", 1),
        ]
        
        for topic_type, num in topic_types:
            for _ in range(num):
                topic = self._generate_topic(topic_type)
                if topic:
                    topics.append(topic)
        
        # 打乱顺序
        random.shuffle(topics)
        return topics[:count]
    
    def _generate_topic(self, topic_type):
        """根据类型生成单个选题"""
        template = self.templates.get(topic_type, "")
        
        # 根据类型填充内容
        if topic_type == "痛点解决":
            pain_points = ["长闭口", "T区出油", "毛孔粗大", "上妆卡粉", "底妆斑驳"]
            solutions = ["3步解决", "这样做就对了", "亲测有效的方法", "一个动作改善"]
            return template.format(
                痛点=random.choice(pain_points),
                解决方案=random.choice(solutions)
            )
        
        elif topic_type == "产品测评":
            products = ["控油水乳", "粉底液", "定妆喷雾", "防晒霜", "精华", "散粉"]
            return template.format(
                数量=random.choice(["3款", "5款", "6款"]),
                产品类型=random.choice(products)
            )
        
        elif topic_type == "科普干货":
            knowledge = ["为什么会长闭口", "控油到底控什么", "刷酸正确姿势", "护肤顺序怎么排"]
            return template.format(知识点=random.choice(knowledge))
        
        elif topic_type == "避坑指南":
            wrong_actions = ["用这个去闭口", "这样护肤", "盲目刷酸", "跟风买产品"]
            consequences = ["越用越严重", "皮肤屏障受损", "闭口更多了", "浪费钱还烂脸"]
            return template.format(
                错误行为=random.choice(wrong_actions),
                后果=random.choice(consequences)
            )
        
        elif topic_type == "教程分享":
            scenes = ["早间", "晚间", "通勤", "约会", "面试"]
            effects = ["简单有效", "省时省力", "效果立竿见影", "新手也能学会"]
            return template.format(
                场景=random.choice(scenes),
                效果=random.choice(effects)
            )
        
        elif topic_type == "好物推荐":
            needs = ["去闭口", "控油", "持妆", "收毛孔", "提亮"]
            return template.format(需求=random.choice(needs))
        
        elif topic_type == "对比测评":
            products = ["粉底液", "精华", "水乳", "防晒", "散粉"]
            return template.format(产品类型=random.choice(products))
        
        return template
    
    def get_weekly_plan(self):
        """生成一周内容计划"""
        days = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
        plan = []
        
        # 一周内容节奏（3-4条）
        post_days = [0, 2, 4, 6]  # 周一、三、五、日
        
        for i, day in enumerate(days):
            if i in post_days:
                topics = self.get_daily_topics(1)
                plan.append({
                    "day": day,
                    "post": True,
                    "topic": topics[0] if topics else "待定",
                    "time": "18:00-19:00（黄金时段）"
                })
            else:
                plan.append({
                    "day": day,
                    "post": False,
                    "task": "互动、学习竞品、准备内容"
                })
        
        return plan


def format_daily_message(topics):
    """格式化每日推送消息"""
    today = datetime.now().strftime("%Y年%m月%d日")
    
    message = f"""
【美妆选题推送】{today}
账号：氧化氢是混油皮

📋 今日推荐选题：

"""
    for i, topic in enumerate(topics, 1):
        message += f"{i}. {topic}\n"
    
    message += """
💡 创作建议：
• 开篇前3秒点出痛点
• 中间干货要有具体方法
• 结尾引导评论互动

⏰ 最佳发布时间：
• 08:00-09:00 早高峰
• 12:00-13:30 午休
• 18:00-19:00 晚高峰（推荐）
• 21:00-23:00 睡前

---
选题来源：美妆热点关键词库
"""
    return message


def format_weekly_message(plan):
    """格式化周计划消息"""
    message = """
📅 本周内容计划

"""
    for item in plan:
        if item["post"]:
            message += f"""{item['day']} ✅ 发布
   选题：{item['topic']}
   时间：{item['time']}

"""
        else:
            message += f"""{item['day']} 📝 准备
   任务：{item['task']}

"""
    
    message += """
💡 本周目标：
• 完成3-4条优质内容
• 每条视频时长60-90秒
• 保持内容垂直（混油皮+闭口）
"""
    return message


if __name__ == "__main__":
    # 测试
    generator = TopicGenerator()
    topics = generator.get_daily_topics(5)
    print(format_daily_message(topics))