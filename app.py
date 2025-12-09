import streamlit as st

# 设置页面配置
st.set_page_config(
    page_title="善择杨萍，以监管名义诈骗募资！！！",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 标题
st.title("📊 善择基金备案信息")
st.markdown("---")

# 1. 协会备案网址
st.header("🔗 协会备案网址")
st.markdown(
    f'<a href="https://gs.amac.org.cn/amac-infodisc/res/pof/manager/2204261004100213.html" target="_blank">'
    'https://gs.amac.org.cn/amac-infodisc/res/pof/manager/2204261004100213.html</a>',
    unsafe_allow_html=True
)
st.markdown("---")

# 2. 显示图片：善择备案产品公示.png
st.header("📋 善择备案产品公示")
st.markdown('<p style="color: red; font-size: 20px; font-weight: bold;">本人梁子莹，身份证号：441421199501010248，曾让家人购买了“深圳善择私募基金”杨萍管理的私募基金， 造成了巨大的亏损，现实名举报这家只有售前、没有售后的黑心管理人</p>', unsafe_allow_html=True)
st.markdown('<p style="color: red; font-size: 20px; font-weight: bold;">两年多以来，没有成立任何一只新产品，早已经被投资人抛弃！协会截图信息如下：</p>', unsafe_allow_html=True)
try:
    st.image("善择备案产品公示.png", use_container_width=True)
except FileNotFoundError:
    st.error("未找到图片文件：善择备案产品公示.png")
st.markdown("---")

# 3. 显示图片：杨萍备案信息.png
st.header("👤 杨萍备案信息")
st.markdown('<p style="color: red; font-size: 20px; font-weight: bold;">推介材料中的个人信息跟协会备案信息严重不符、严重造假！！！</p>', unsafe_allow_html=True)
st.markdown('<p style="color: red; font-size: 20px; font-weight: bold;">没在中金财富干过1天，见人就吹自己是中金财富首席；招商资管干了1年多，是信评，就吹牛管理200亿，实际为0！！！</p>', unsafe_allow_html=True)
try:
    st.image("杨萍备案信息.png", use_container_width=True)
except FileNotFoundError:
    st.error("未找到图片文件：杨萍备案信息.png")
st.markdown("---")

# 4. 显示图片：推介材料第四页.png
st.header("📄 推介材料第四页")
st.markdown('<p style="color: red; font-size: 20px; font-weight: bold;">竟然敢以监管的名义，诈骗募资！！！</p>', unsafe_allow_html=True)
st.markdown('<p style="color: red; font-size: 20px; font-weight: bold;">请问深圳证监局，你们有下属基金协会专家委员会吗？？？，有请杨秘书做委员吗？？？</p>', unsafe_allow_html=True)
try:
    st.image("推介材料第四页.png", use_container_width=True)
except FileNotFoundError:
    st.error("未找到图片文件：推介材料第四页.png")
st.markdown("---")

# 5. 显示图片：推介材料第7页.png
st.header("📄 推介材料第7页")
st.markdown('<p style="color: red; font-size: 20px; font-weight: bold;">一年200亿，中金财富大首席！！！秘书上位，就是牛逼啊，哈哈哈！！！</p>', unsafe_allow_html=True)
try:
    st.image("推介材料第7页.png", use_container_width=True)
except FileNotFoundError:
    st.error("未找到图片文件：推介材料第7页.png")

# 页脚
st.markdown("---")
st.markdown(
    '<div style="text-align: center; color: #666; padding: 20px;">'
    '善择私募证券投资基金管理合伙企业（有限合伙）</div>',
    unsafe_allow_html=True
)

