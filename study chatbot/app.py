from flask import Flask, render_template, request, redirect, url_for
import random

app = Flask(__name__)

programming_answers = {
    "python": "Python is great for beginners and pros. Focus on data structures (list, dict, set), OOP, exceptions, and built-in modules. Practice with small projects and unit tests.",
    "javascript": "JavaScript is core for web development. Learn scoping, closures, async/await, promises, and the DOM. Understand ES6+ features, and practice with a simple front-end project.",
    "algorithms": "Key algorithms: sorting (quick, merge), search (binary), and graph traversal (DFS/BFS). Start with time/space complexity and implement in code to get confidence.",
    "data structures": "Know arrays, linked lists, stacks, queues, hash maps, trees, and graphs. Understand tradeoffs for insertion, lookup, and memory usage.",
    "sql": "SQL basics: SELECT, JOIN, GROUP BY, HAVING, subqueries, and indexing strategies. Practice with sample datasets to optimize query performance.",
    "react": "React is a component-based UI library. Master JSX, state/props, hooks (useState, useEffect), and component lifecycle. Build a small app to learn data flow.",
}

interview_tips = [
    "Review fundamental concepts before interviews. Speak clearly about your tradeoffs and decisions.",
    "Practice coding problems with a timer and explain your thought process aloud.",
    "Ask clarifying questions before coding; it shows communication skills and prevents assumptions.",
    "Write clean, readable code and run through edge cases manually in the interview.",
    "Discuss testing strategy and deployment considerations if the role is full-stack.",
]

motivational_responses = [
    "You’re doing great. Every question you practice increases your confidence and skill.",
    "Keep going: consistency beats intensity. A little review every day adds up fast.",
    "Remember that interview performance is much about attitude—stay calm and curious.",
    "Even if one answer is hard, you can recover by staying honest and showing learning mindset.",
]

study_questions = [
    "What is polymorphism in object-oriented programming?",
    "Explain the difference between a list and a dictionary in Python.",
    "What is a promise in JavaScript and why is it useful?",
    "How do you find the time complexity of an algorithm?",
    "Describe SQL JOIN and when to use INNER JOIN vs LEFT JOIN.",
    "What are React hooks and why are they used?",
]

fallback_response = (
    "That’s a solid question! If it’s about programming concepts, I can share definitions and examples. "
    "If it’s an interview-style question, I can give tips on approach and confidence. "
    "Try asking something like 'Explain Python list comprehension' or 'How to prepare for technical interviews'."
)


def answer_question(question: str) -> str:
    q = (question or "").strip().lower()
    if not q:
        return "Please type a question about programming topics, interview tips, or motivation."

    # programming topics detection
    for key in programming_answers:
        if key in q:
            return programming_answers[key]

    # interview tips detection
    if any(word in q for word in ["interview", "tips", "prepare", "resume", "behavior"]):
        return random.choice(interview_tips)

    # motivational detection
    if any(word in q for word in ["motivate", "confidence", "stress", "tired", "nervous"]):
        return random.choice(motivational_responses)

    # combined/helpful response fallback
    if any(word in q for word in ["how", "why", "what", "when", "which"]):
        return (
            "Here’s a general approach: 1) Clarify the question 2) Break it into steps 3) Write readable code 4) Check edge cases. "
            "You can also ask me for a specific topic like 'explain recursion' or 'coding interview tips'."
        )

    return fallback_response


@app.route("/", methods=["GET", "POST"])
def home():
    q = ""
    a = ""
    next_index = 0

    if request.method == "POST":
        action = request.form.get("action", "ask")
        stored_index = request.form.get("q_index", "0")
        try:
            next_index = int(stored_index)
        except ValueError:
            next_index = 0

        if action == "next_question":
            q = study_questions[next_index]
            a = answer_question(q)
            next_index = (next_index + 1) % len(study_questions)
        else:
            q = request.form.get("question", "").strip()
            if q:
                a = answer_question(q)
            else:
                a = "Please enter a question so I can help."

    return render_template("index.html", question=q, answer=a, q_index=next_index)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
