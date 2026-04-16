import streamlit as st
from datetime import datetime
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import (
    ACCOUNT_NAME, 
    ACCOUNT_POSITIONING, 
    HOT_KEYWORDS, 
    COMPETITORS,
    BEST_POST_TIMES
)
from topics import TopicGenerator, format_daily_message, format_weekly_message
from push import WeChatPusher
from content_manager import (
    load_contents, save_contents, add_content, update_content, delete_content,
    load_records, add_publish_record,
    get_all_platforms, get_templates,
    save_video, load_videos, delete_video, update_video, format_file_size
)

st.set_page_config(
    page_title="美妆选题推送系统",
    page_icon="💄",
    layout="wide"
)

st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #FF6B9D;
        text-align: center;
        margin-bottom: 2rem;
    }
    .topic-card {
        background-color: #FFF0F5;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .keyword-tag {
        background-color: #FFE4E1;
        padding: 0.3rem 0.8rem;
        border-radius: 15px;
        margin: 0.2rem;
        display: inline-block;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-header">💄 美妆选题推送系统</h1>', unsafe_allow_html=True)
st.markdown(f'<p style="text-align: center; color: #666;">账号：{ACCOUNT_NAME}</p>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5 = st.tabs(["📋 每日选题", "📅 周计划", "📝 内容创作", "⚙️ 设置", "📊 数据概览"])

with tab1:
    st.header("今日选题推荐")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        if st.button("🎲 生成新选题", type="primary", use_container_width=True):
            st.rerun()
        
        generator = TopicGenerator()
        topics = generator.get_daily_topics(5)
        
        today = datetime.now().strftime("%Y年%m月%d日")
        st.subheader(f"📅 {today}")
        
        for i, topic in enumerate(topics, 1):
            st.markdown(f"""
            <div class="topic-card">
                <strong>{i}. {topic}</strong>
            </div>
            """, unsafe_allow_html=True)
        
        st.divider()
        st.subheader("💡 创作建议")
        st.markdown("""
        - **开篇前3秒**：点出痛点，抓住注意力
        - **中间内容**：干货要有具体方法
        - **结尾引导**：引导评论互动
        """)
        
        st.subheader("⏰ 最佳发布时间")
        for time in BEST_POST_TIMES:
            st.markdown(f"- {time}")
    
    with col2:
        st.subheader("📱 推送到微信")
        
        if st.button("📤 推送今日选题", use_container_width=True):
            with st.spinner("正在推送..."):
                pusher = WeChatPusher()
                content = format_daily_message(topics)
                success = pusher.send("【美妆选题】今日推荐", content)
                
                if success:
                    st.success("✅ 推送成功！请查看微信")
                else:
                    st.error("❌ 推送失败，请检查配置")
        
        if st.button("🧪 测试推送", use_container_width=True):
            with st.spinner("正在测试..."):
                pusher = WeChatPusher()
                success = pusher.send(
                    "测试推送",
                    f"发送时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
                )
                
                if success:
                    st.success("✅ 测试成功！")
                else:
                    st.error("❌ 测试失败")

with tab2:
    st.header("本周内容计划")
    
    generator = TopicGenerator()
    plan = generator.get_weekly_plan()
    
    cols = st.columns(7)
    days = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
    
    for i, (col, day) in enumerate(zip(cols, days)):
        with col:
            item = plan[i]
            if item["post"]:
                st.markdown(f"""
                <div style="background-color: #E8F5E9; padding: 1rem; border-radius: 10px; text-align: center;">
                    <h4>{day}</h4>
                    <p>✅ 发布</p>
                    <small>{item['topic'][:15]}...</small>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style="background-color: #FFF8E1; padding: 1rem; border-radius: 10px; text-align: center;">
                    <h4>{day}</h4>
                    <p>📝 准备</p>
                    <small>{item['task'][:10]}...</small>
                </div>
                """, unsafe_allow_html=True)
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 本周目标")
        st.markdown("""
        - 完成 3-4 条优质内容
        - 每条视频时长 60-90秒
        - 保持内容垂直（混油皮+闭口）
        """)
    
    with col2:
        if st.button("📤 推送周计划", use_container_width=True):
            with st.spinner("正在推送..."):
                pusher = WeChatPusher()
                content = format_weekly_message(plan)
                success = pusher.send("【美妆选题】本周计划", content)
                
                if success:
                    st.success("✅ 推送成功！")
                else:
                    st.error("❌ 推送失败")

with tab3:
    st.header("📝 内容创作")
    
    platforms = get_all_platforms()
    templates = get_templates()
    
    st.markdown("### ✍️ 创建新内容")
    
    create_col1, create_col2 = st.columns([3, 2])
    
    with create_col1:
        template_names = ["自定义"] + [t["name"] for t in templates]
        selected_template = st.selectbox("选择模板", template_names)
        
        default_title = ""
        default_content = ""
        default_tags = "混油皮, 护肤分享"
        
        if selected_template != "自定义":
            template = next((t for t in templates if t["name"] == selected_template), None)
            if template:
                default_title = template["title"]
                default_content = template["content"]
                default_tags = ", ".join(template["tags"])
        
        content_title = st.text_input("📌 标题", value=default_title, placeholder="输入内容标题...", key="new_title")
        
        uploaded_video = st.file_uploader(
            "🎬 上传视频（可选）",
            type=["mp4", "mov", "avi", "mkv", "webm"],
            help="支持 MP4, MOV, AVI, MKV, WEBM 格式"
        )
        
        if uploaded_video:
            st.video(uploaded_video)
            st.caption(f"📁 {uploaded_video.name} ({format_file_size(uploaded_video.size)})")
        
        content_body = st.text_area(
            "📝 正文内容",
            value=default_content,
            height=250,
            placeholder="在这里编辑你的内容..."
        )
        
        col_tags, col_status = st.columns([2, 1])
        with col_tags:
            content_tags = st.text_input("🏷️ 标签（逗号分隔）", value=default_tags)
        with col_status:
            content_status = st.selectbox("📊 状态", ["草稿", "待发布", "已发布"])
        
        col_save, col_copy = st.columns(2)
        with col_save:
            if st.button("💾 保存内容", type="primary", use_container_width=True):
                if content_title:
                    new_content = add_content(
                        title=content_title,
                        content=content_body,
                        tags=[t.strip() for t in content_tags.split(",") if t.strip()]
                    )
                    
                    if uploaded_video:
                        video_info = save_video(uploaded_video, content_title, content_body)
                        new_content["video_id"] = video_info["id"]
                        update_content(new_content["id"], video_id=video_info["id"])
                    
                    update_content(new_content["id"], status=content_status)
                    st.success(f"✅ 已保存！ID: {new_content['id']}")
                    st.rerun()
                else:
                    st.error("❌ 标题不能为空")
        
        with col_copy:
            if st.button("📋 复制全部内容", use_container_width=True):
                full_content = f"{content_title}\n\n{content_body}\n\n{' '.join(['#' + t.strip() for t in content_tags.split(',') if t.strip()])}"
                st.code(full_content, language=None)
    
    with create_col2:
        st.markdown("### 🚀 一键发布")
        st.markdown("点击按钮跳转到平台发布页面：")
        
        for platform_name, platform_info in platforms.items():
            st.link_button(
                f"{platform_info['icon']} {platform_name}",
                platform_info['url'],
                use_container_width=True
            )
        
        st.divider()
        
        st.markdown("### 📊 快速统计")
        contents = load_contents()
        videos = load_videos()
        
        col_stat1, col_stat2 = st.columns(2)
        with col_stat1:
            st.metric("📝 草稿数", len([c for c in contents if c.get("status") != "已发布"]))
        with col_stat2:
            st.metric("🎬 视频数", len(videos))
    
    st.divider()
    
    st.markdown("### 📚 内容库")
    
    content_tabs = st.tabs(["📝 全部内容", "🎬 视频内容", "📄 文字内容"])
    
    with content_tabs[0]:
        all_contents = load_contents()
        if all_contents:
            for content in all_contents[:15]:
                has_video = "video_id" in content or any(v.get("content_id") == content["id"] for v in load_videos())
                video_icon = "🎬 " if has_video else ""
                status_badge = {"草稿": "🟡", "待发布": "🟠", "已发布": "🟢"}.get(content.get("status", "草稿"), "⚪")
                
                with st.expander(f"{video_icon}{status_badge} {content['title'][:35]}... ({content['created_at'][:10]})"):
                    col_info, col_actions = st.columns([2, 1])
                    
                    with col_info:
                        st.markdown(f"**标签**: {', '.join(content['tags'])}")
                        st.markdown(f"**状态**: {content.get('status', '草稿')}")
                        st.markdown(f"**创建**: {content['created_at']}")
                        
                        if content.get('content'):
                            st.markdown("**正文预览**:")
                            st.text(content['content'][:150] + "..." if len(content['content']) > 150 else content['content'])
                        
                        if has_video:
                            st.markdown("**📎 包含视频**")
                    
                    with col_actions:
                        status_options = ["草稿", "待发布", "已发布"]
                        current_status = content.get("status", "草稿")
                        if current_status not in status_options:
                            current_status = "草稿"
                        
                        new_status = st.selectbox(
                            "修改状态",
                            status_options,
                            index=status_options.index(current_status),
                            key=f"status_c_{content['id']}"
                        )
                        
                        if st.button("💾 保存", key=f"save_c_{content['id']}"):
                            update_content(content["id"], status=new_status)
                            st.success("已更新！")
                        
                        st.markdown("---")
                        st.markdown("**发布到：**")
                        
                        for platform_name, platform_info in platforms.items():
                            if st.button(f"{platform_info['icon']}", key=f"pub_{platform_name}_{content['id']}"):
                                add_publish_record(content["id"], content["title"], platform_name, "pending")
                                st.success(f"已记录发布到 {platform_name}")
                        
                        st.markdown("---")
                        
                        if st.button("🗑️ 删除", key=f"del_c_{content['id']}"):
                            delete_content(content["id"])
                            st.rerun()
        else:
            st.info("暂无内容，开始创作吧！")
    
    with content_tabs[1]:
        videos = load_videos()
        if videos:
            for video in videos:
                with st.expander(f"🎬 {video['title']} ({format_file_size(video['size'])})"):
                    col_info, col_actions = st.columns([2, 1])
                    
                    with col_info:
                        st.video(video['filepath'])
                        st.markdown(f"""
                        **文件**: {video['original_name']}  
                        **大小**: {format_file_size(video['size'])}  
                        **创建**: {video['created_at']}  
                        **状态**: {video['status']}
                        """)
                        
                        if video.get('description'):
                            st.markdown(f"**描述**: {video['description']}")
                    
                    with col_actions:
                        video_status_options = ["未发布", "已发布", "编辑中"]
                        video_current_status = video.get('status', '未发布')
                        if video_current_status not in video_status_options:
                            video_current_status = "未发布"
                        
                        new_status = st.selectbox(
                            "状态",
                            video_status_options,
                            index=video_status_options.index(video_current_status),
                            key=f"v_status_{video['id']}"
                        )
                        
                        if st.button("💾 更新", key=f"v_update_{video['id']}"):
                            update_video(video['id'], status=new_status)
                            st.success("已更新！")
                        
                        if st.button("🗑️ 删除", key=f"v_del_{video['id']}"):
                            delete_video(video['id'])
                            st.rerun()
        else:
            st.info("暂无视频")
    
    with content_tabs[2]:
        text_contents = [c for c in load_contents() if "video_id" not in c]
        if text_contents:
            for content in text_contents[:10]:
                status_badge = {"草稿": "🟡", "待发布": "🟠", "已发布": "🟢"}.get(content.get("status", "草稿"), "⚪")
                
                with st.expander(f"{status_badge} {content['title'][:35]}..."):
                    st.markdown(f"**标签**: {', '.join(content['tags'])}")
                    st.text(content['content'][:200] + "..." if len(content['content']) > 200 else content['content'])
        else:
            st.info("暂无纯文字内容")

with tab4:
    st.header("账号设置")
    
    st.subheader("🎯 账号定位")
    st.info(ACCOUNT_POSITIONING.strip())
    
    st.divider()
    
    st.subheader("🔑 热点关键词库")
    
    keyword_cols = st.columns(4)
    categories = [
        ("护肤相关", HOT_KEYWORDS[:12]),
        ("底妆相关", HOT_KEYWORDS[12:17]),
        ("妆容相关", HOT_KEYWORDS[17:24]),
        ("热门话题", HOT_KEYWORDS[24:])
    ]
    
    for col, (category, keywords) in zip(keyword_cols, categories):
        with col:
            st.markdown(f"**{category}**")
            for kw in keywords:
                st.markdown(f'<span class="keyword-tag">{kw}</span>', unsafe_allow_html=True)
    
    st.divider()
    
    st.subheader("👥 竞品博主")
    
    for competitor in COMPETITORS:
        st.markdown(f"""
        <div style="background-color: #F5F5F5; padding: 1rem; border-radius: 10px; margin: 0.5rem 0;">
            <strong>{competitor['name']}</strong> | {competitor['platform']} | ID: {competitor['id']}
        </div>
        """, unsafe_allow_html=True)

with tab5:
    st.header("数据概览")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("关键词数量", len(HOT_KEYWORDS))
    
    with col2:
        st.metric("内容模板", 7)
    
    with col3:
        st.metric("竞品博主", len(COMPETITORS))
    
    with col4:
        st.metric("最佳发布时段", len(BEST_POST_TIMES))
    
    st.divider()
    
    st.subheader("📈 今日数据记录")
    
    with st.form("daily_stats"):
        col1, col2 = st.columns(2)
        
        with col1:
            views = st.number_input("播放量", min_value=0, value=0)
            likes = st.number_input("点赞数", min_value=0, value=0)
            comments = st.number_input("评论数", min_value=0, value=0)
        
        with col2:
            shares = st.number_input("分享数", min_value=0, value=0)
            followers = st.number_input("新增关注", min_value=0, value=0)
            date = st.date_input("日期", datetime.now())
        
        submitted = st.form_submit_button("保存数据", type="primary")
        
        if submitted:
            st.success(f"✅ 数据已保存：{date}")
            st.json({
                "日期": str(date),
                "播放量": views,
                "点赞数": likes,
                "评论数": comments,
                "分享数": shares,
                "新增关注": followers
            })

st.divider()
st.markdown("""
<div style="text-align: center; color: #999; padding: 1rem;">
    <p>💄 美妆选题推送系统 | 每天运行获取最新选题推荐</p>
    <p>💡 提示：点击"推送到微信"将选题发送到手机</p>
</div>
""", unsafe_allow_html=True)