from sklearn.metrics.pairwise import cosine_similarity
from text_to_vactor import convertTextToVectors

def cosineSimilarity(expactedAnswer,botAnswer):

    vec1 = convertTextToVectors(expactedAnswer)
    vec2 = convertTextToVectors(botAnswer)

    # Flatten the nested lists to 1D arrays
    vec1_flat = vec1[0]
    vec2_flat = vec2[0]

    cos_sim = cosine_similarity([vec1_flat], [vec2_flat])[0][0]

    # Calculate symmetric similarity
    symmetric_sim = (cos_sim + cosine_similarity([vec2_flat], [vec1_flat])[0][0]) / 2
    return cos_sim


