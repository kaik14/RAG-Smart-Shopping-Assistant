md5_path = "./md5.text"

#Chorma
collection_name = "rag"
persist_directory = "./chorma_db"


#spliter
chunk_size = 1000
chunk_overlap = 200
separators = ["\n\n", "\n,",".","!","?","，","。","、","！","？"," ",""]
max_split_char_number = 1000      #文本分割的阈值