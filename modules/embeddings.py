from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

def normalize_skills(extracted_skills, canonical_skills, threshold=0.6):
    normalized = set()

    canon_embeddings = model.encode(canonical_skills, convert_to_tensor=True)

    for skill in extracted_skills:
        skill_emb = model.encode(skill, convert_to_tensor=True)
        similarities = util.cos_sim(skill_emb, canon_embeddings)[0]

        best_idx = similarities.argmax().item()
        best_score = similarities[best_idx].item()

        if best_score >= threshold:
            normalized.add(canonical_skills[best_idx])

    return list(normalized)
