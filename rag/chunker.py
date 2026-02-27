def chunk_grants(grants):
    chunks = []
    metadata = []

    for grant in grants:
        for rule in grant["eligibility"]:
            chunks.append(rule)
            metadata.append(grant)

    return chunks, metadata