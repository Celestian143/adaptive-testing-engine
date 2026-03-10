import os
import sys

# Ensure the app module can be found when this script is run directly
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.database import questions_collection

questions = [
    {
        "question": "The paradox of the author's argument is that while it supposedly advocates against ______, it is itself replete with dogmatic assertions.",
        "options": ["flexibility", "dogmatism", "open-mindedness", "skepticism", "inquiry"],
        "correct_answer": "dogmatism",
        "difficulty": 0.4,
        "topic": "Text Completion",
        "tags": ["verbal", "vocabulary"]
    },
    {
        "question": "If 3x - 4 = 11, what is the value of x^2?",
        "options": ["9", "16", "25", "36"],
        "correct_answer": "25",
        "difficulty": 0.2,
        "topic": "Algebra",
        "tags": ["quant", "linear-equations"]
    },
    {
        "question": "Despite the ______ of the terrain, the explorers managed to reach the summit within the allotted time.",
        "options": ["pleasantness", "ruggedness", "predictability", "flatness", "tranquility"],
        "correct_answer": "ruggedness",
        "difficulty": 0.3,
        "topic": "Text Completion",
        "tags": ["verbal", "vocabulary"]
    },
    {
        "question": "A rectangle has a length of 2x and a width of x. If the area is 50, what is the perimeter?",
        "options": ["20", "30", "40", "50"],
        "correct_answer": "30",
        "difficulty": 0.5,
        "topic": "Geometry",
        "tags": ["quant", "rectangles"]
    },
    {
        "question": "The CEO's ______ approach to management alienated many of her subordinates, who felt that their input was undervalued.",
        "options": ["collaborative", "laissez-faire", "autocratic", "egalitarian", "consultative"],
        "correct_answer": "autocratic",
        "difficulty": 0.5,
        "topic": "Text Completion",
        "tags": ["verbal", "vocabulary"]
    },
    {
        "question": "If x > 0 and y < 0, which of the following must be positive?",
        "options": ["x + y", "x - y", "y - x", "xy"],
        "correct_answer": "x - y",
        "difficulty": 0.4,
        "topic": "Number Properties",
        "tags": ["quant", "inequalities"]
    },
    {
        "question": "The novel's convoluted plot and ______ characters made it difficult for readers to remain engaged.",
        "options": ["compelling", "one-dimensional", "sympathetic", "dynamic", "multifaceted"],
        "correct_answer": "one-dimensional",
        "difficulty": 0.6,
        "topic": "Sentence Equivalence",
        "tags": ["verbal", "reading"]
    },
    {
        "question": "Company A produces 500 widgets per hour, and Company B produces 400 widgets per hour. How many hours will it take both companies working together to produce 4500 widgets?",
        "options": ["4", "5", "6", "9"],
        "correct_answer": "5",
        "difficulty": 0.4,
        "topic": "Word Problems",
        "tags": ["quant", "rates"]
    },
    {
        "question": "In her latest essay, the critic argues that the filmmaker's reliance on CGI is not merely a stylistic choice but a ______ that masks the underlying narrative weakness.",
        "options": ["boon", "crutch", "catalyst", "hallmark", "revelation"],
        "correct_answer": "crutch",
        "difficulty": 0.7,
        "topic": "Text Completion",
        "tags": ["verbal", "vocabulary"]
    },
    {
        "question": "What is the probability of rolling a sum of 7 with two fair six-sided dice?",
        "options": ["1/6", "1/12", "1/36", "7/36"],
        "correct_answer": "1/6",
        "difficulty": 0.5,
        "topic": "Probability",
        "tags": ["quant", "probability"]
    },
    {
        "question": "The scientist's assertion that the phenomenon was completely unprecedented was undermined by the discovery of ______ historical records describing similar events.",
        "options": ["anomalous", "apocryphal", "copious", "spurious", "sparse"],
        "correct_answer": "copious",
        "difficulty": 0.8,
        "topic": "Text Completion",
        "tags": ["verbal", "vocabulary"]
    },
    {
        "question": "If the ratio of boys to girls in a class is 3:5 and there are 40 students total, how many girls are there?",
        "options": ["15", "20", "25", "30"],
        "correct_answer": "25",
        "difficulty": 0.3,
        "topic": "Ratios",
        "tags": ["quant", "proportions"]
    },
    {
        "question": "Unlike his predecessor, who was known for her unyielding rhetoric, the newly elected official adopted a more ______ tone, seeking common ground with political opponents.",
        "options": ["intransigent", "conciliatory", "bellicose", "strident", "polemical"],
        "correct_answer": "conciliatory",
        "difficulty": 0.8,
        "topic": "Text Completion",
        "tags": ["verbal", "vocabulary"]
    },
    {
        "question": "Triangle ABC is a right triangle with legs of length 6 and 8. What is the length of the hypotenuse?",
        "options": ["10", "12", "14", "100"],
        "correct_answer": "10",
        "difficulty": 0.2,
        "topic": "Geometry",
        "tags": ["quant", "triangles"]
    },
    {
        "question": "The author's prose is often criticized for being ______, filled with unnecessary jargon and overly complex sentence structures.",
        "options": ["lucid", "turgid", "succinct", "pellucid", "cogent"],
        "correct_answer": "turgid",
        "difficulty": 0.9,
        "topic": "Text Completion",
        "tags": ["verbal", "vocabulary"]
    },
    {
        "question": "If |2x - 5| = 11, what are the possible values of x?",
        "options": ["8, -3", "3, -8", "8, 3", "-8, -3"],
        "correct_answer": "8, -3",
        "difficulty": 0.6,
        "topic": "Algebra",
        "tags": ["quant", "absolute-value"]
    },
    {
        "question": "The sheer ______ of the evidence presented during the trial made it almost impossible for the jury to reach any conclusion other than guilty.",
        "options": ["paucity", "dearth", "preponderance", "obscurity", "ambiguity"],
        "correct_answer": "preponderance",
        "difficulty": 0.9,
        "topic": "Text Completion",
        "tags": ["verbal", "vocabulary"]
    },
    {
        "question": "A circle is inscribed in a square with side length 4. What is the area of the circle?",
        "options": ["2π", "4π", "8π", "16π"],
        "correct_answer": "4π",
        "difficulty": 0.6,
        "topic": "Geometry",
        "tags": ["quant", "circles"]
    },
    {
        "question": "The debate was marked by a surprising lack of ______, with both sides resorting to ad hominem attacks rather than addressing the substance of the arguments.",
        "options": ["acrimony", "decorum", "vitriol", "animosity", "rancor"],
        "correct_answer": "decorum",
        "difficulty": 0.7,
        "topic": "Text Completion",
        "tags": ["verbal", "vocabulary"]
    },
    {
        "question": "What is the sum of the prime number between 10 and 20?",
        "options": ["41", "60", "72", "100"],
        "correct_answer": "60",
        "difficulty": 0.7,
        "topic": "Number Properties",
        "tags": ["quant", "primes"]
    }
]

def seed_db():
    print("Clearing existing questions...")
    questions_collection.delete_many({})
    print(f"Inserting {len(questions)} new questions...")
    questions_collection.insert_many(questions)
    print("Database seeded successfully with 20 GRE-style questions.")

if __name__ == "__main__":
    seed_db()