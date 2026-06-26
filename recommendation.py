# --- 1. DATA CATALOG ---
# We use a master vocabulary to ensure tags match perfectly
item_catalog = {
    "AI Foundations": ["AI", "Python", "Data"],
    "Cloud Security": ["Cloud", "Security", "AWS"],
    "Auto-Scaling Systems": ["Cloud", "Automation", "Python"],
    "Data Science 101": ["Python", "Data", "Statistics"]
}

# --- 2. SIMILARITY ENGINE ---
# Jaccard Similarity: (Intersection / Union)
def calculate_similarity(user_interests, item_tags):
    user_set = set(user_interests)
    item_set = set(item_tags)
    
    intersection = len(user_set.intersection(item_set))
    union = len(user_set.union(item_set))
    
    return intersection / union if union != 0 else 0

# --- 3. RECOMMENDATION PIPELINE ---
def get_recommendations(user_interests):
    scores = {}
    for item, tags in item_catalog.items():
        score = calculate_similarity(user_interests, tags)
        scores[item] = score
    
    # Sort items by score in descending order
    return sorted(scores.items(), key=lambda x: x[1], reverse=True)

# --- 4. EXECUTION ---
user_input = ["Python", "AI"] # User profile vector
recommendations = get_recommendations(user_input)

print(f"Recommendations for interests {user_input}:")
for item, score in recommendations:
    print(f"- {item} (Match Score: {score:.2f})")