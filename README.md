
# 💰 FinWise AI – AI-Powered Personal Finance Assistant

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

## 📌 Project Overview

FinWise AI is an AI-powered personal finance management application designed to simplify expense tracking, budgeting, financial analysis, and savings management.

The application leverages Google Gemini and natural language processing to extract structured expense information from everyday conversations. It also provides a context-aware AI financial assistant that helps users understand their spending patterns and make informed budgeting decisions.

FinWise AI combines Generative AI, structured data validation, database management, and interactive data visualization into a unified financial management platform.

---

## 🚀 Key Features

### 📊 Financial Dashboard
- Monthly income and expense overview
- Remaining income calculation
- Savings rate calculation
- Interactive financial visualizations
- Monthly budget overview

### 📝 Manual Expense Tracking
- Add expenses with description, amount, category, and date
- Store transactions in a persistent SQLite database
- Categorize expenses for better financial management

### 🤖 AI-Powered Expense Extraction
- Enter expenses using natural language
- Extract multiple transactions from a single input
- Automatically categorize expenses using Google Gemini
- Validate structured AI outputs using Pydantic
- Preview and confirm expenses before saving

### 📈 Financial Analytics
- Category-wise expense distribution
- Daily spending trends
- Monthly spending analysis
- Highest spending category identification
- Average transaction calculation

### 🎯 Budget Tracker
- Set monthly financial budgets
- Monitor budget utilization
- Receive warnings when spending reaches 80% of the budget
- Identify when the monthly budget is exceeded

### 💬 Conversational AI Assistant
- Ask questions about personal financial records
- Receive context-aware financial insights
- Analyze spending habits and savings
- Get practical budgeting suggestions
- Maintain conversational context during the session

### 📋 Transaction History
- View previously recorded expenses
- Delete unwanted transactions
- Track historical income and budget changes

### 📥 Financial Reports
- Download financial records in CSV format
- Generate monthly and all-time expense reports
- Filter reports by expense category
- Export income and budget history

### 🎨 User Interface
- Modern dark-themed dashboard
- Professional sidebar navigation
- Interactive charts and financial metrics
- Organized multi-page application experience

---

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core application development |
| Streamlit | Web application interface |
| Google Gemini API | Generative AI and expense extraction |
| Pydantic | Structured output and data validation |
| SQLite | Persistent database management |
| Pandas | Financial data processing and analysis |
| Plotly | Interactive data visualization |
| HTML & CSS | User interface customization |
| Python-dotenv | Environment variable management |
| Streamlit Option Menu | Sidebar navigation |
| uv | Python dependency management |
| Git & GitHub | Version control |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface]

    B --> C[Manual Expense Entry]
    B --> D[AI Expense Entry]
    B --> E[AI Financial Assistant]
    B --> F[Financial Dashboard]

    D --> G[Google Gemini API]
    G --> H[Pydantic Validation]
    H --> I[User Confirmation]

    C --> J[SQLite Database]
    I --> J

    J --> K[Pandas Data Processing]
    K --> L[Plotly Visualization]
    K --> M[Financial Context]

    M --> E
    E --> N[Google Gemini API]

    L --> F
    N --> B
```

---

## 🧠 How AI Expense Extraction Works

### Example Input

> I spent 250 on biryani, 500 on petrol and 1200 on a shirt.

### Structured AI Output

```json
{
    "expenses": [
        {
            "description": "Biryani",
            "amount": 250,
            "category": "Food"
        },
        {
            "description": "Petrol",
            "amount": 500,
            "category": "Transportation"
        },
        {
            "description": "Shirt",
            "amount": 1200,
            "category": "Shopping"
        }
    ]
}
```

### Processing Workflow

1. The user enters expenses in natural language.
2. Google Gemini extracts transaction information.
3. Pydantic validates the structured JSON response.
4. Extracted transactions are displayed for confirmation.
5. Confirmed transactions are stored in SQLite.
6. Financial dashboards and analytics are updated.

---

## 📂 Project Structure

```text
FinWise-AI/
│
├── app.py                 # Main Streamlit application
├── ai_engine.py           # AI expense extraction
├── chatbot.py             # Conversational AI assistant
├── database.py            # SQLite database operations
├── analytics.py           # Financial analysis and charts
├── schemas.py             # Pydantic data models
├── style.css              # Custom application styling
│
├── .streamlit/
│   └── config.toml        # Streamlit theme configuration
│
├── src/
│   └── finwise_ai/
│       └── __init__.py
│
├── .env                   # Local API key (not tracked)
├── .gitignore             # Git exclusion rules
├── .python-version        # Python version configuration
├── pyproject.toml         # Project dependencies
├── uv.lock                # Dependency lock file
└── README.md              # Project documentation
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.11
- Git
- uv package manager
- Google Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/Adarshjha04/FinWise-AI.git
cd FinWise-AI
```

### 2. Install Dependencies

```bash
uv sync
```

### 3. Configure the Gemini API Key

Generate an API key from Google AI Studio:

https://aistudio.google.com/apikey

Create a `.env` file in the root directory and add:

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit your actual API key to GitHub.

### 4. Run the Application

```bash
uv run streamlit run app.py
```

### 5. Open the Application

Visit the following address in your browser:

```text
http://localhost:8501
```

The SQLite database is initialized automatically when the application starts.

---

## 💬 Example AI Assistant Questions

- How much did I spend this month?
- Which category has the highest expenses?
- Am I exceeding my monthly budget?
- What is my current savings rate?
- How can I reduce unnecessary expenses?
- Summarize my monthly financial activity.

---

## 🔐 Data Privacy and Security

- API credentials are managed using environment variables.
- API keys and local database files are excluded from Git tracking.
- AI-generated expense records are validated using Pydantic.
- Users confirm AI-extracted expenses before database insertion.
- Parameterized SQL queries are used for database operations.

Financial records are stored locally in SQLite. However, expense descriptions, financial context, and chat messages used by AI features may be transmitted to Google Gemini for processing.

The current version is intended as a single-user educational application and does not include authentication or database encryption.

---

## 🎓 Learning Outcomes

This project demonstrates practical implementation of:

- Generative AI application development
- Large Language Model integration
- Prompt engineering
- Structured AI outputs
- Pydantic data validation
- Context-aware conversational AI
- SQL and database management
- Financial data analytics
- Interactive data visualization
- Streamlit session state management
- Modular Python programming
- Git and GitHub version control

---

## 🔮 Future Enhancements

- User authentication and individual accounts
- AI-powered receipt scanning using OCR
- Voice-based expense entry
- Financial forecasting
- Recurring expense management
- Personalized savings goals
- PDF financial report generation
- Multi-currency support
- Cloud database integration
- Automated application testing
- Cloud deployment

---

## ⚠️ Disclaimer

FinWise AI is an educational personal finance management project. AI-generated financial insights may contain inaccuracies and should not be considered professional financial or investment advice.

---

## 👨‍💻 Author

**Adarsh Jha**

B.Tech – Artificial Intelligence and Machine Learning

Passionate about Artificial Intelligence, Generative AI, Python Development, and building real-world intelligent applications.

---

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a star.

**Built with Python, Generative AI, and a passion for innovation.**
