"""
美妆选题推送系统 - 微信推送模块
支持 Server酱 和 WxPusher 两种方式
"""
import requests
from config import SERVERCHAN_KEY, WXPUSHER_TOKEN, WXPUSHER_UID


class WeChatPusher:
    def __init__(self):
        self.serverchan_key = SERVERCHAN_KEY
        self.wxpusher_token = WXPUSHER_TOKEN
        self.wxpusher_uid = WXPUSHER_UID
    
    def send(self, title, content):
        """发送消息到微信"""
        results = []
        
        # 尝试 Server酱
        if self.serverchan_key:
            result = self._send_via_serverchan(title, content)
            results.append(("Server酱", result))
        
        # 尝试 WxPusher
        if self.wxpusher_token and self.wxpusher_uid:
            result = self._send_via_wxpusher(title, content)
            results.append(("WxPusher", result))
        
        # 如果都没配置
        if not results:
            print("⚠️ 未配置微信推送服务")
            print("请配置 config.py 中的 SERVERCHAN_KEY 或 WXPUSHER_TOKEN")
            return False
        
        # 检查结果
        for service, success in results:
            if success:
                print(f"✅ {service} 推送成功")
                return True
            else:
                print(f"❌ {service} 推送失败")
        
        return False
    
    def _send_via_serverchan(self, title, content):
        """通过 Server酱 发送"""
        try:
            url = f"https://sctapi.ftqq.com/{self.serverchan_key}.send"
            data = {
                "title": title,
                "desp": content
            }
            response = requests.post(url, data=data, timeout=10)
            result = response.json()
            return result.get("code") == 0
        except Exception as e:
            print(f"Server酱推送失败: {e}")
            return False
    
    def _send_via_wxpusher(self, title, content):
        """通过 WxPusher 发送"""
        try:
            url = "http://wxpusher.zjiecode.com/api/send/message"
            data = {
                "appToken": self.wxpusher_token,
                "content": f"<h3>{title}</h3>{content}",
                "contentType": 2,  # 2表示HTML
                "uids": [self.wxpusher_uid]
            }
            response = requests.post(url, json=data, timeout=10)
            result = response.json()
            return result.get("code") == 1000
        except Exception as e:
            print(f"WxPusher推送失败: {e}")
            return False


def push_daily_topics(topics):
    """推送每日选题"""
    from topics import format_daily_message
    
    pusher = WeChatPusher()
    title = "【美妆选题】今日推荐"
    content = format_daily_message(topics)
    
    return pusher.send(title, content)


def push_weekly_plan(plan):
    """推送周计划"""
    from topics import format_weekly_message
    
    pusher = WeChatPusher()
    title = "【美妆选题】本周计划"
    content = format_weekly_message(plan)
    
    return pusher.send(title, content)


if __name__ == "__main__":
    # 测试推送
    pusher = WeChatPusher()
    pusher.send("测试推送", "这是一条测试消息，如果你收到了，说明配置成功！")