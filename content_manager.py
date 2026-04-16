import json
import os
import shutil
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
VIDEO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "videos")
CONTENT_FILE = os.path.join(DATA_DIR, "contents.json")
RECORDS_FILE = os.path.join(DATA_DIR, "records.json")
VIDEOS_FILE = os.path.join(DATA_DIR, "videos.json")

PLATFORMS = {
    "抖音": {
        "url": "https://creator.douyin.com/creator-micro/content/upload",
        "color": "#000000",
        "icon": "🎵"
    },
    "小红书": {
        "url": "https://creator.xiaohongshu.com/publish/publish",
        "color": "#FF2442",
        "icon": "📕"
    },
    "微博": {
        "url": "https://weibo.com",
        "color": "#E6162D",
        "icon": "🐦"
    },
    "B站": {
        "url": "https://member.bilibili.com/platform/home",
        "color": "#00A1D6",
        "icon": "📺"
    },
    "视频号": {
        "url": "https://channels.weixin.qq.com",
        "color": "#07C160",
        "icon": "📹"
    }
}

CONTENT_TEMPLATES = [
    {
        "name": "产品测评",
        "title": "混油皮{产品}测评，真实使用感受分享",
        "content": """【产品信息】
产品名称：
品牌：
价格：
购买渠道：

【使用感受】
质地：
肤感：
效果：
优点：
缺点：

【适合人群】
混油皮 ✅
敏感肌 ❓

【推荐指数】⭐⭐⭐⭐⭐

#混油皮 #产品测评 #护肤分享""",
        "tags": ["混油皮", "产品测评", "护肤分享"]
    },
    {
        "name": "护肤教程",
        "title": "混油皮{场景}护肤流程，{效果}",
        "content": """【适用肤质】
混油皮 ✅
有闭口困扰的姐妹 ✅

【步骤详解】

1️⃣ 第一步：
产品：
手法：
注意事项：

2️⃣ 第二步：
产品：
手法：
注意事项：

3️⃣ 第三步：
产品：
手法：
注意事项：

【常见问题】
Q:
A:

#混油皮护肤 #护肤教程 #去闭口""",
        "tags": ["混油皮护肤", "护肤教程", "去闭口"]
    },
    {
        "name": "红黑榜",
        "title": "混油皮{品类}红黑榜，这些别踩雷！",
        "content": """【红榜 ✅】

🟢 产品1：
推荐理由：
适合人群：

🟢 产品2：
推荐理由：
适合人群：

🟢 产品3：
推荐理由：
适合人群：

【黑榜 ❌】

🔴 产品1：
踩雷原因：
不适合人群：

🔴 产品2：
踩雷原因：
不适合人群：

【总结】
混油皮选品要点：
1.
2.
3.

#红黑榜 #混油皮 #避坑指南""",
        "tags": ["红黑榜", "混油皮", "避坑指南"]
    },
    {
        "name": "日常分享",
        "title": "混油皮姐妹{主题}",
        "content": """姐妹们，今天来聊聊{主题}

我的情况：
混油皮，{具体问题}

{正文内容}

如果你也有同样困扰，评论区告诉我！

#混油皮 #护肤分享 #日常""",
        "tags": ["混油皮", "护肤分享", "日常"]
    }
]

def ensure_data_dir():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def load_contents():
    ensure_data_dir()
    if os.path.exists(CONTENT_FILE):
        with open(CONTENT_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_contents(contents):
    ensure_data_dir()
    with open(CONTENT_FILE, "w", encoding="utf-8") as f:
        json.dump(contents, f, ensure_ascii=False, indent=2)

def add_content(title, content, tags, topic_source=""):
    contents = load_contents()
    new_content = {
        "id": datetime.now().strftime("%Y%m%d%H%M%S"),
        "title": title,
        "content": content,
        "tags": tags,
        "topic_source": topic_source,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": "draft"
    }
    contents.insert(0, new_content)
    save_contents(contents)
    return new_content

def update_content(content_id, **kwargs):
    contents = load_contents()
    for content in contents:
        if content["id"] == content_id:
            content.update(kwargs)
            content["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            break
    save_contents(contents)

def delete_content(content_id):
    contents = load_contents()
    contents = [c for c in contents if c["id"] != content_id]
    save_contents(contents)

def load_records():
    ensure_data_dir()
    if os.path.exists(RECORDS_FILE):
        with open(RECORDS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_records(records):
    ensure_data_dir()
    with open(RECORDS_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

def add_publish_record(content_id, title, platform, status="pending"):
    records = load_records()
    record = {
        "id": datetime.now().strftime("%Y%m%d%H%M%S"),
        "content_id": content_id,
        "title": title,
        "platform": platform,
        "status": status,
        "published_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S") if status == "published" else None
    }
    records.insert(0, record)
    save_records(records)
    return record

def get_platform_link(platform_name):
    return PLATFORMS.get(platform_name, {}).get("url", "#")

def get_all_platforms():
    return PLATFORMS

def get_templates():
    return CONTENT_TEMPLATES

def ensure_video_dir():
    if not os.path.exists(VIDEO_DIR):
        os.makedirs(VIDEO_DIR)

def save_video(uploaded_file, title="", description=""):
    ensure_video_dir()
    ensure_data_dir()
    
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    file_ext = os.path.splitext(uploaded_file.name)[1]
    filename = f"{timestamp}{file_ext}"
    filepath = os.path.join(VIDEO_DIR, filename)
    
    with open(filepath, "wb") as f:
        shutil.copyfileobj(uploaded_file, f)
    
    video_info = {
        "id": timestamp,
        "filename": filename,
        "filepath": filepath,
        "original_name": uploaded_file.name,
        "title": title or uploaded_file.name,
        "description": description,
        "size": os.path.getsize(filepath),
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": "未发布",
        "platforms": []
    }
    
    videos = load_videos()
    videos.insert(0, video_info)
    save_videos(videos)
    
    return video_info

def load_videos():
    ensure_data_dir()
    if os.path.exists(VIDEOS_FILE):
        with open(VIDEOS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_videos(videos):
    ensure_data_dir()
    with open(VIDEOS_FILE, "w", encoding="utf-8") as f:
        json.dump(videos, f, ensure_ascii=False, indent=2)

def delete_video(video_id):
    videos = load_videos()
    for video in videos:
        if video["id"] == video_id:
            if os.path.exists(video["filepath"]):
                os.remove(video["filepath"])
            break
    videos = [v for v in videos if v["id"] != video_id]
    save_videos(videos)

def update_video(video_id, **kwargs):
    videos = load_videos()
    for video in videos:
        if video["id"] == video_id:
            video.update(kwargs)
            video["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            break
    save_videos(videos)

def get_video_path(video_id):
    videos = load_videos()
    for video in videos:
        if video["id"] == video_id:
            return video["filepath"]
    return None

def format_file_size(size_bytes):
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    elif size_bytes < 1024 * 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.1f} MB"
    else:
        return f"{size_bytes / (1024 * 1024 * 1024):.1f} GB"