import streamlit as st
from knowledge_base import KnowledgeBaseService
import time


#添加网页标题
st.title("知识库更新服务")

#file_uploader
uploader_file = st.file_uploader(
    label="请上传TXT文件",
    type=['txt'],
    accept_multiple_files=False #只能穿一个文件
)


if "service" not in st.session_state:
    st.session_state["service"] = KnowledgeBaseService()


if uploader_file is not None:
    file_name = uploader_file.name
    file_type = uploader_file.type
    file_size = uploader_file.size / 1024 #KB

    st.subheader(f"文件名：{file_name}")
    st.write(f"文件类型：{file_type} | 文件大小：{file_size:.2f} KB")

    #get value -> bytes -> decode('utf-8')
    text = uploader_file.getvalue().decode('utf-8')

    with st.spinner("载入知识库中..."):         #在spinner内的代码执行过程中 会有一个转圈动画
        time.sleep(1)
        result = st.session_state["service"].upload_by_str(text, file_name)
        st.write(result)

