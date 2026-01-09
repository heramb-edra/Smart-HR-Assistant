from services.supabase_client import SupabaseClient

client = SupabaseClient()

# Check if documents exist
result = client.supabase.table('documents').select('*').execute()
print(f"Documents in database: {len(result.data)}\n")

if result.data:
    print(f"First document: {result.data[0]['content'][:100]}...")

# Test the search function
print("\nTesting search...")
query = "holiday policies"
results = client.search_similar(query, limit=3)
print(f"Search results: {len(results)}")

if results:
    for i, doc in enumerate(results):
        print(f"\nResult {i+1}:")
        print(f"Content: {doc['content'][:100]}...")
        print(f"Similarity: {doc.get('similarity', 'N/A')}")
else:
    print("No results found from search")