import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import logging
from typing import List, Dict

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class InterneeSupportBot:
    """
    AI Chatbot for Internship Support.
    Uses TF-IDF Similarity to map user queries to the best FAQ response.
    """
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self.faqs = [
            {"question": "How do I apply for an internship?", "answer": "You can apply via the Internee.pk portal by creating a profile and selecting your desired track."},
            {"question": "What is the duration of the internship?", "answer": "Most internships at Internee.pk range from 4 to 12 weeks, depending on the program."},
            {"question": "Do I get a certificate after completion?", "answer": "Yes, all interns who successfully complete their tasks and pass the final evaluation receive a digital certificate."},
            {"question": "Is the internship paid?", "answer": "Internee.pk offers both paid and unpaid internships. Please check the specific job description for details."},
            {"question": "How do I submit my tasks?", "answer": "Tasks should be submitted through the learning management system (LMS) dashboard before the deadline."}
        ]
        self.questions = [faq['question'] for faq in self.faqs]
        self.question_vectors = self.vectorizer.fit_transform(self.questions)

    def get_response(self, user_query: str, threshold: float = 0.3) -> str:
        """
        Retrieves the best response for a user query.
        """
        query_vector = self.vectorizer.transform([user_query])
        similarities = cosine_similarity(query_vector, self.question_vectors).flatten()
        
        best_match_idx = np.argmax(similarities)
        max_similarity = similarities[best_match_idx]
        
        if max_similarity >= threshold:
            logger.info(f"Matched query with {max_similarity:.2f} confidence.")
            return self.faqs[best_match_idx]['answer']
        else:
            logger.warning(f"Low confidence ({max_similarity:.2f}) for query: {user_query}")
            return "I'm sorry, I couldn't find a specific answer to that. Would you like to speak with a human support agent?"

    def add_faq(self, question: str, answer: str):
        """
        Dynamically adds new knowledge to the bot.
        """
        self.faqs.append({"question": question, "answer": answer})
        self.questions.append(question)
        self.question_vectors = self.vectorizer.fit_transform(self.questions)
        logger.info(f"Added new FAQ: {question}")

if __name__ == "__main__":
    bot = InterneeSupportBot()
    
    print("\n--- Internee.pk Support Chatbot ---")
    print("Type 'quit' to exit.")
    
    test_queries = [
        "How can I get my certificate?",
        "How long does the internship last?",
        "Where should I upload my work?",
        "Tell me about the stipend",
        "What is the weather today?" # Should trigger fallback
    ]
    
    for query in test_queries:
        print(f"\nUser: {query}")
        response = bot.get_response(query)
        print(f"Bot: {response}")
