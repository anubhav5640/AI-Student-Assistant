# knowledge_base.py
# Simple rule-based knowledge base for Student Assistant

KB = {
    "greeting": {
        "keywords": ["hi", "hello", "hey"],
        "response": "Hello! I am your AI-based Student Assistant. How can I help you?"
    },

    "syllabus": {
        "keywords": ["syllabus", "course", "units", "topics"],
        "response": "The syllabus generally includes unit-wise topics, course outcomes, and recommended books. Please refer to your department syllabus document."
    },

    "exam": {
        "keywords": ["exam", "pattern", "marks", "paper"],
        "response": "The exam pattern usually consists of internal assessment and an end semester examination. Focus on important units and previous year questions."
    },

    "study": {
        "keywords": ["study", "prepare", "tips"],
        "response": "Study tips: Make a timetable, revise daily, practice previous year questions, and focus on understanding concepts."
    },

    "project": {
        "keywords": ["project", "minor", "report"],
        "response": "For minor projects, follow proper documentation, include diagrams, screenshots, and explain your logic clearly."
    },

    "ai": {
        "keywords": ["ai", "artificial intelligence"],
        "response": "Artificial Intelligence (AI) is the ability of machines to perform tasks that usually require human intelligence, such as learning and decision making."
    },

    "baba": {
        "keywords": ["baba"],
        "response": "Baba mode activated 😄 Please keep queries academic and respectful."
    },
    "hod": {
        "keywords": ["hod"],
        "response": "Please approve my minor project."
    },

    "default": {
        "keywords": [],
        "response": "Sorry, I could not understand your query. Please ask about syllabus, exams, study tips, AI, or projects."
    }
}
