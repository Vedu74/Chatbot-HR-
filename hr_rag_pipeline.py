import google.generativeai as genai
import chromadb
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("AIzaSyA3h8G4H2atamEuMxszr57MH8ZiajjlxAo"))
model = genai.GenerativeModel('models/gemini-2.5-flash')

def get_hr_answer(user_query):
    try:
        # Connect to the database in snapshots folder
        current_dir = os.path.dirname(os.path.abspath(__file__))
        db_path = os.path.join(current_dir, "snapshots") 
        client = chromadb.PersistentClient(path=db_path)
        collection = client.get_collection(name="hires")

        # RAG: Retrieve the 5 most relevant data rows
        # Change n_results from 5 to 15
        results = collection.query(
            query_texts=[user_query],
            n_results=15  # This ensures it finds the Master record even if there are many Leave records
        )
        context = "\n".join(results['documents'][0])

        prompt = f"""
        You are an HR Analytics Expert. Use the DATA provided below to answer the QUESTION.
        DATA:
        {context}

        QUESTION:
        {user_query}

        INSTRUCTIONS:
        - Be concise and data-driven.
        - If a calculation is needed (like attrition rate), explain the math briefly.
        - If data is missing, state it clearly.
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"System Error: {str(e)}"