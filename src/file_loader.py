from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader,TextLoader,Docx2txtLoader,JSONLoader

class Mainloader:
    def __init__(self,path="data"):
        self.documents=[]
        self.path=path
    
    def document_loader(self):
        self.documents+=DirectoryLoader(self.path,glob="**/*.pdf",loader_cls=PyPDFLoader).load()
        print("pdf loaded")
        self.documents+=DirectoryLoader(self.path,
                                        glob="**/*.docx",
                                        loader_cls=Docx2txtLoader).load()
        print("doc file loaded")
        self.documents+=DirectoryLoader(self.path,
                                        glob="**/*.txt",
                                        loader_cls=TextLoader,
                                        loader_kwargs={"encoding":"utf-8"}).load()
        print("text file loaded")
        self.documents+=DirectoryLoader(self.path,
                                        glob="**/*.json",
                                        loader_cls=JSONLoader,
                                        loader_kwargs={"jq_schema":".",
                                                       "text_content":False},).load()
        print("All files loaded sucessfully")
        return self.documents