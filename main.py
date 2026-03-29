from rag_pipeline import prepare_free_vector_store, get_free_response

print("Starting Free AI Assistant...")
# Ensure sample.txt exists!
# Updated line
vectorstore = prepare_free_vector_store("TestAutomationusingSeleniumWebDriverJavaPreview.pdf")
print("System Ready. Ask me anything about your file!")

while True:
    q = input("\nYou: ")
    if q.lower() in ["exit", "quit"]: break
    
    answer = get_free_response(q, vectorstore)
    print(f"\nAI: {answer}")