from src.file_loader import Mainloader
from src.chunking import chunker
from src.vectorizer import vectorize


ml=Mainloader()
doc=ml.document_loader()


ch=chunker(doc)
chunk=ch.recursive_overlap()
# ch.sementic_chunk()
# ch.para_chunk()
# ch.fixed_chunk()

vec=vectorize(chunk)
vec.load_or_create_graph_vectorstore()

