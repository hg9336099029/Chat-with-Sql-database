# Chat-SQL: AI-Powered SQL Database Chatbot

A Streamlit-based application that allows users to interact with SQL databases using natural language queries powered by LangChain and Groq's LLM.

## Features

- **Natural Language Queries**: Ask questions about your database in plain English
- **Multiple Database Support**: Connect to SQLite or MySQL databases
- **Real-time Streaming**: Get responses with streaming text for better user experience
- **Secure API Key Management**: Enter your Groq API key securely in the sidebar

## Prerequisites

- Python 3.8+
- Groq API key (get one from [Groq Console](https://console.groq.com/))
- SQLite database (included) or MySQL server (optional)

## Installation

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd Chat-SQL
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up the database:
   - For SQLite: The `student.db` file is included with sample data
   - For MySQL: Set up your MySQL server and create a database

## Usage

1. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

2. In the sidebar:
   - Select your database type (SQLite or MySQL)
   - If using MySQL, enter your connection details
   - Enter your Groq API key

3. Start chatting with your database using natural language queries!

## Example Queries

- "How many students are there?"
- "What is the average marks?"
- "Show me students with marks above 80"
- "List all students in class 10th"

## Project Structure

```
Chat-SQL/
├── app.py                 # Main Streamlit application
├── sqlite.py              # Script to create SQLite database
├── student.db             # SQLite database file
├── requirements.txt       # Python dependencies
├── README.md              # This file
└── .gitignore            # Git ignore rules
```

## Dependencies

- streamlit: Web app framework
- langchain: LLM framework
- langchain-groq: Groq integration for LangChain
- langchain-community: Community tools and utilities
- sqlalchemy: Database ORM
- mysql-connector-python: MySQL connector

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source. Feel free to use and modify as needed.

## Support

If you encounter any issues, please check:
- Your Groq API key is valid
- Database connection details are correct
- All dependencies are installed
- Python version is 3.8+