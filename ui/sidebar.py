
import streamlit as st


def sidebar():
    st.sidebar.title("MES - Quản lý sản xuất")

    st.sidebar.markdown("---")

    st.sidebar.subheader("Thông tin người dùng")

    role = st.sidebar.selectbox(
        "Chọn vai trò",
        [
            "Quản trị hệ thống",
            "Kế hoạch viên",
            "Tổ trưởng ca",
            "Công nhân vận hành",
            "Nhân viên QC",
            "Quản đốc"
        ]
    )

    st.session_state["role"] = role

    st.sidebar.markdown("---")
    st.sidebar.caption("Hệ thống MES giả định")
    st.sidebar.caption("Học phần ME6182")
