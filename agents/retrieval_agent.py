from rag.embedder import embed

def retrieve_schemes(profile, vector_store):

    query = f"""
    Sector: {profile['sector']}
    Years: {profile['years_since_registration']}
    Turnover: {profile['annual_turnover']}
    """

    query_embedding = embed([query])[0]
    results = vector_store.search(query_embedding)

    unique = {}
    for r in results:
        unique[r["scheme_id"]] = r

    return list(unique.values())