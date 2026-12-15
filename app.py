import streamlit as st

# 角色口令配置（正式环境放到 st.secrets 里，这里演示用）
ROLE_PASSWORDS = {
    "biz2024": "business",  # 业务同事
    "admin888": "admin",  # 你自己
}

# ---------- 1. 口令验证 ----------
if "role" not in st.session_state:
    st.title("🔐 请输入访问口令")
    pwd = st.text_input("口令", type="password")
    if st.button("进入"):
        role = ROLE_PASSWORDS.get(pwd)
        if role:
            st.session_state.role = role
            st.rerun()
        else:
            st.error("口令错误")
    st.stop()  # 没登录就停在这里，不往下渲染

role = st.session_state.role

# ---------- 2. 根据角色组装页面 ----------
page_biz = st.Page("page_biz.py", title="业务处理")
page_admin = st.Page("page_admin.py", title="管理配置")

if role == "admin":
    pages = [page_biz, page_admin]
else:  # business
    pages = [page_biz]

pg = st.navigation(pages)
pg.run()
