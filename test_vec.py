from common.vec import build_index, add_to_index, search_similar, get_embedding

# Sample documents
documents = [
    "The sky is blue.",
    "The sun is bright.",
    "The dog is brown.",
    "The cat is black.",
]

# Build the initial index
print("Building the FAISS index...")
build_index(documents)

# Add a new document to the index
new_document = ["The grass is green."]
print("Adding a new document to the index...")
add_to_index(new_document)

# Search for similar documents
query = "The sky is clear."
print(f"Searching for documents similar to: '{query}'")
distances, indices = search_similar(query, k=2)

print(f"Distances: {distances}")
print(f"Indices: {indices}")

# Test get_embedding
embedding = get_embedding("This is a test sentence.")
print(f"Embedding shape: {embedding.shape}")
