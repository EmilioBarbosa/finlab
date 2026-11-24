from fastembed import LateInteractionTextEmbedding, SparseTextEmbedding, TextEmbedding

from ..config.settings import settings


class EmbeddingService:
    def __init__(self):
        self.dense_model = TextEmbedding(settings.dense_model)
        self.sparse_model = SparseTextEmbedding(settings.sparse_model)
        self.colbert_model = LateInteractionTextEmbedding(settings.colbert_model)

    def embed_query(self, query: str):
        dense = next(iter(self.dense_model.query_embed([query]))).tolist()
        sparse = next(iter(self.sparse_model.query_embed([query]))).as_object()
        colbert = next(iter(self.colbert_model.query_embed([query]))).tolist()
        
        return dense, sparse, colbert
