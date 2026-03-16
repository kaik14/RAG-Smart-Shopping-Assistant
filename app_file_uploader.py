import streamlit as st

#添加网页标题
st.title("知识库更新服务")

#file_uploader
uploader_file = st.file_uploader(
    label="请上传TXT文件",
    type=['txt'],
    accept_multiple_files=False #只能穿一个文件
)

if uploader_file is not None:
    file_name = uploader_file.name
    file_type = uploader_file.type
    file_size = uploader_file.size / 1024 #KB

    st.subheader(f"文件名：{file_name}")
    st.write(f"文件类型：{file_type} | 文件大小：{file_size:.2f} KB")

    #get value -> bytes -> decode('utf-8')
    text = uploader_file.getvalue().decode('utf-8')
    st.write(text)