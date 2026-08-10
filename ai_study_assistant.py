# AI Study Assistant
# Module 5: AI Tools & Mini Project


def display_menu():
    print("\n" + "=" * 45)
    print("           AI STUDY ASSISTANT")
    print("=" * 45)
    print("1. Generate study prompt")
    print("2. Generate quiz prompt")
    print("3. Generate summary prompt")
    print("4. Exit")
    print("=" * 45)


def get_topic():
    topic = input("\nEnter the topic you want to study: ")

    while not topic.strip():
        print("Topic cannot be empty.")
        topic = input("Enter the topic you want to study: ")

    return topic


def generate_study_prompt(topic):
    return f"""
You are a helpful study assistant.

Explain the topic "{topic}" in simple language.

Include:
1. A short definition
2. Important concepts
3. A simple real-world example
4. Five key points
5. Three questions for self-practice

Keep the explanation beginner-friendly.
"""


def generate_quiz_prompt(topic):
    return f"""
Create a short quiz about "{topic}".

Requirements:
- Create 5 multiple-choice questions.
- Provide 4 options for each question.
- Mark the correct answer.
- Give a one-line explanation for each answer.
- Keep the questions suitable for a beginner.
"""


def generate_summary_prompt(topic):
    return f"""
Create concise study notes about "{topic}".

Include:
- Definition
- Main concepts
- Important points
- Real-world applications
- Common mistakes or misconceptions

Use simple language and bullet points.
"""


def main():
    while True:
        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            topic = get_topic()
            print("\nGenerated AI Study Prompt:")
            print(generate_study_prompt(topic))

        elif choice == "2":
            topic = get_topic()
            print("\nGenerated AI Quiz Prompt:")
            print(generate_quiz_prompt(topic))

        elif choice == "3":
            topic = get_topic()
            print("\nGenerated AI Summary Prompt:")
            print(generate_summary_prompt(topic))

        elif choice == "4":
            print("\nThank you for using the AI Study Assistant!")
            break

        else:
            print("\nInvalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
