from langchain_chroma import Chroma
import config_data as config


class VectorStoreService(object):
    def __init__(self, embedding):
        """
        :param embedding: 嵌入模型的传入
        """
        self.embedding = embedding

        self.vector_store = Chroma(
            collection_name=config.collection_name,
            embedding_function=self.embedding,
            persist_directory=config.persist_directory,
        )

    def get_retriever(self):
        """返回向量检索器，方便加入chain"""
        return self.vector_store.as_retriever(search_kwargs={"k": config.similarity_threshold})


if __name__ == '__main__':
    from langchain_community.embeddings import DashScopeEmbeddings
    retriever = VectorStoreService(DashScopeEmbeddings(model="text-embedding-v4")).get_retriever()

    res = retriever.invoke("我的体重180斤，尺码推荐")
    print(res)

# 取库（从向量库检索内容）
# 对应文件：vector_stores.py

# 处理逻辑

# 创建 Chroma 对象（指向同一个 persist_directory）
# 提供一个 get_retriever() 方法
# 返回一个“检索器”
# 设置检索参数，比如 k=similarity_threshold
# 一句话
# vector_stores.py 负责从向量库里“根据问题找到相关片段”。