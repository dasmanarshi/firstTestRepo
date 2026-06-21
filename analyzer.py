# A function that takes a list of strings and returns only the ones containing the word "AI" or "Artificial Intelligence" (case-insensitive)
def filter_ai_strings(strings):   
    return [s for s in strings if "ai" in s.lower() or "artificial intelligence" in s.lower()]


# Generate sample strings and test the filter
sample_strings = [
    "Artificial Intelligence is transformative",
    "Machine learning algorithms",
    "AI-powered chatbots revolutionize support",
    "Data science and analytics",
    "The AI revolution continues",
    "Cloud computing solutions",
    "AI and automation go hand in hand",
    "Python programming",
    "Advanced AI models",
    "Web development trends"
]

# Call the function and print results
result = filter_ai_strings(sample_strings)
print("Sample Strings:")
for s in sample_strings:
    print(f"  - {s}")

print("\nFiltered Results (containing 'AI'):")
for s in result:
    print(f"  - {s}")

