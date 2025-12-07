readme: |
  # Netflix FAQ Chatbot

  This project is a simple FAQ chatbot that answers common Netflix questions using **LangChain**, **Groq LLM**, and **ChromaDB**.
  It loads a small custom Netflix FAQ dataset and retrieves the most relevant answer based on user input.

  ---

  ## 📁 Project Structure

      Netflix_FAQ_Chatbot/
      │
      ├── netflix_chatbot.py        # Main chatbot script
      ├── netflix_faq_dataset.csv   # Netflix FAQ dataset
      ├── requirements.txt          # Required Python libraries
      ├── .gitignore                # Ignored files (venv, .env, etc.)
      └── README.md                 # Project documentation

  ---

  ## 🚀 How to Run the Chatbot

  ### 1. Create & activate a virtual environment
      python3 -m venv venv
      source venv/bin/activate

  ### 2. Install dependencies
      pip install -r requirements.txt

  ### 3. Add your Groq API key  
  Create a file named `.env` in the project folder containing:

      GROQ_API_KEY=your_api_key_here

  ### 4. Run the chatbot
      python netflix_chatbot.py

  ---

  ## 📊 Dataset Information

  The chatbot uses a custom CSV file named **`netflix_faq_dataset.csv`** with two columns:

  - `question`
  - `answer`

  These text entries are converted into vector embeddings, allowing the chatbot to retrieve the closest matching answer.

  ---

  ## Technologies Used

  - **Python 3**
  - **LangChain**
  - **Groq LLM** (`llama-3.1-8b-instant`)
  - **ChromaDB** (vector database)
  - **Sentence Transformers** (`all-MiniLM-L6-v2`) for embeddings


  ---

  ## 📌 Notes

  - `.env` is not included for security reasons.
  - `venv/` is ignored to keep the repository small.
  - This project was created for an academic assignment involving NLP and LLM concepts.
