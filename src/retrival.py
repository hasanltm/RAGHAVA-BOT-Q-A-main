class retrive:
    def __init__(self):
        pass

    def top_k(self,question,vector_db,TOP_K):
        retrive=vector_db.as_retriever(search_kwargs={"k":TOP_K})
        retrive_doc=retrive.invoke(question)
        context="\n\n".join(doc.page_content for doc in retrive_doc)
        return context
    
    def mmr_retrival(self,question,vector_db,TOP_K):
        retrive=vector_db.max_marginal_relevance_search(query=question,k=TOP_K,fetch_k=20,lambda_mult=0.5)
        retrive_doc=retrive.invoke(question)
        context="\n\n".join(doc.page_content for doc in retrive_doc)
        return context
    