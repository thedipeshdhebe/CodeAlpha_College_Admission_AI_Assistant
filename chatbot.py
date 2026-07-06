import pandas as pd
from sentence_transformers import SentenceTransformer, util

# -------------------------------------
# Load FAQ Dataset
# -------------------------------------
faq_data = pd.read_csv("faq.csv")

# -------------------------------------
# Load Pre-trained AI Model
# -------------------------------------
print("Loading AI model... Please wait.")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("AI model loaded successfully!")

# -------------------------------------
# Encode FAQ Questions
# -------------------------------------
question_embeddings = model.encode(
    faq_data["Question"].tolist(),
    convert_to_tensor=True
)

# -------------------------------------
# Function to Get Answer
# -------------------------------------
def get_answer(user_question):

    # Convert user question into embedding
    user_embedding = model.encode(
        user_question,
        convert_to_tensor=True
    )

    # Compute cosine similarity
    similarities = util.cos_sim(
        user_embedding,
        question_embeddings
    )[0]

    # Find best matching FAQ
    best_match = similarities.argmax().item()

    confidence = similarities[best_match].item()

    # Confidence Threshold
    if confidence < 0.50:
        return (
            "❓ Sorry, I couldn't find a suitable answer.\n\n"
            "Try asking questions related to:\n"
            "• Admissions\n"
            "• Eligibility\n"
            "• Fees\n"
            "• Hostel\n"
            "• Documents\n"
            "• Scholarships\n"
            "• Placements"
        )

    return faq_data.iloc[best_match]["Answer"]


# -------------------------------------
# Terminal Testing
# -------------------------------------
if __name__ == "__main__":

    print("=" * 55)
    print("🎓 College Admission AI Assistant")
    print("=" * 55)
    print("Type 'exit' to quit.\n")

    while True:

        question = input("You: ")

        if question.lower() == "exit":
            print("\n🤖 Thank you! Have a great day.")
            break

        answer = get_answer(question)

        print("\n🤖", answer)
        print()