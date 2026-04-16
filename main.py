"""
美妆选题推送系统 - 主程序
运行方式：python3 main.py
"""
import sys
from datetime import datetime
from topics import TopicGenerator, format_daily_message, format_weekly_message
from push import push_daily_topics, push_weekly_plan


def main():
    print("=" * 50)
    print("💄 美妆选题推送系统")
    print("   账号：氧化氢是混油皮")
    print("=" * 50)
    print()
    
    # 检查命令行参数
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "daily":
            run_daily()
        elif command == "weekly":
            run_weekly()
        elif command == "test":
            run_test()
        else:
            print_help()
    else:
        # 默认运行每日推送
        run_daily()


def run_daily():
    print("📋 生成每日选题...")
    generator = TopicGenerator()
    topics = generator.get_daily_topics(5)
    
    # 打印到控制台
    print(format_daily_message(topics))
    
    # 推送到微信
    print("\n📱 推送到微信...")
    success = push_daily_topics(topics)
    
    if success:
        print("✅ 推送成功！")
    else:
        print("⚠️ 推送失败，请检查配置")


def run_weekly():
    print("📅 生成周计划...")
    generator = TopicGenerator()
    plan = generator.get_weekly_plan()
    
    # 打印到控制台
    print(format_weekly_message(plan))
    
    # 推送到微信
    print("\n📱 推送到微信...")
    success = push_weekly_plan(plan)
    
    if success:
        print("✅ 推送成功！")
    else:
        print("⚠️ 推送失败，请检查配置")


def run_test():
    print("🧪 测试推送...")
    from push import WeChatPusher
    pusher = WeChatPusher()
    success = pusher.send(
        "测试推送",
        f"这是一条测试消息\n发送时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )
    
    if success:
        print("✅ 测试成功！请检查微信是否收到消息")
    else:
        print("❌ 测试失败，请检查配置")


def print_help():
    print("使用方法：")
    print("  python3 main.py daily   - 生成并推送每日选题")
    print("  python3 main.py weekly  - 生成并推送周计划")
    print("  python3 main.py test    - 测试微信推送")


if __name__ == "__main__":
    main()