from sentence_transformers import SentenceTransformer, util

# Load once (VERY IMPORTANT for your laptop)
model = SentenceTransformer('all-MiniLM-L6-v2')

def ai_similarity(text1, text2):
    emb1 = model.encode(text1, convert_to_tensor=True)
    emb2 = model.encode(text2, convert_to_tensor=True)
    return util.cos_sim(emb1, emb2).item()