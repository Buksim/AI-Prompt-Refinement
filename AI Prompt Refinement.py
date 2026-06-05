# Prompt Engineering Practice Tool
def evaluate_prompt(prompt):
    score = 0

    # Check length
    if len(prompt) > 30:
        score += 1

    # Check for context
    if "for" in prompt.lower() or "about" in prompt.lower():
        score += 1

    # Check for specificity
    if len(prompt.split()) > 8:
        score += 1

    print("\n=== PROMPT EVALUATION ===")
    print(f"Prompt: {prompt}")
    print(f"Score: {score}/3")

    if score == 3:
        print("Excellent prompt!")
    elif score == 2:
        print("Good prompt. Add more details.")
    else:
        print("Prompt is too vague.")

def refine_prompt(prompt):
    improved = (
        f"Provide a detailed and well-structured response about {prompt} "
        f"with examples and explanations."
    )
    return improved

def main():
    print("=== Prompt Engineering Trainer ===")
    prompt = input("\nEnter a prompt: ")
    evaluate_prompt(prompt)
    choice = input("\nRefine this prompt? (y/n): ")
    if choice.lower() == "y":
        improved = refine_prompt(prompt)
        print("\n=== IMPROVED PROMPT ===")
        print(improved)

if __name__ == "__main__":
    main()