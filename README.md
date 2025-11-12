# Admin Panel - AI-Powered Query System

An AI-powered natural language query system with role-based access control for educational administration. Admins can ask questions in plain English and get filtered results based on their access permissions.

## 🎯 Project Overview

This system demonstrates AI-powered natural language querying with role-based access control. Built for the Admin Panel, it allows admins to query student data using plain English while ensuring they only see data within their assigned scope (grade, class, or region).


## 📸 Screenshots

### Main Interface
![Admin Panel Interface](images/app-interface.png)

### Query Example
![Natural Language Query Example](images/query-example.png)

### Role-Based Access Control
![RBAC Demonstration](images/role-based-access-control.png)

### Admin Selection
![Admin Selection](images/admin-dropdown.png)

## ✨ Key Features

### 1. Natural Language Querying
- Ask questions in plain English
- Powered by LangChain + Google Gemini 2.5 Flash (FREE)
- Supports complex queries about homework, quizzes, performance, and schedules

### 2. Role-Based Access Control (RBAC)
Three admin types with different access levels:
- **Grade Admin**: Access all classes in assigned grade + region
- **Class Admin**: Access specific class in assigned grade + region  
- **Region Admin**: Access all grades/classes in assigned region

**Security**: Admins can ONLY see data within their scope. No access to platform-wide data or other admins' information.

### 3. Interactive Streamlit UI
- Clean, intuitive interface
- Admin selection dropdown
- Query input with example suggestions
- Results display with query history
- Real-time statistics

## 📁 Project Structure

```
admin-panel/
├── data/
│   ├── students.json          # 10 sample students (3 grades, 3 regions)
│   └── admins.json             # 4 admins with different roles
├── src/
│   ├── __init__.py
│   ├── data_access.py          # RBAC logic and data filtering
│   └── query_processor.py      # AI query processing with LangChain
├── app.py                      # Streamlit web application
├── test_system.py              # Automated tests (no API key needed)
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🚀 Quick Setup (5 Minutes)

### Prerequisites
- Python 3.8 or higher
- **AI Provider** (choose one):
  - 🎉 **Google Gemini 2.5 Flash** (FREE - Recommended & Tested) - [Get free key](https://aistudio.google.com/app/apikey)
  - 💰 OpenAI GPT-3.5 (Paid - Supported but not tested) - [Get key](https://platform.openai.com/api-keys)

> **⚠️ Important**: This project was developed and tested exclusively with **Google Gemini 2.5 Flash** due to lack of OpenAI credits. While OpenAI support is implemented, it has not been tested and results may vary or fail. **We strongly recommend using Gemini 2.5 Flash** for reliable, tested performance.

### Installation

1. **Clone or download this repository**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Create and activate a virtual environment** (optional but recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

4. **Get your API key**

   **Free API Key (Google AI Studio)**
   - Visit: [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
   - Sign in with your Google account
   - Click **"Create API Key"**
   - Copy the key (starts with `AIza...`)

   **OpenAI API Key** (⚠️ Note: This is a paid API key, this will require credits to test/demo)
   - Visit: [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
   - Sign in with your account
   - Create a new secret key
   - Copy the key (starts with `sk-...`)


5. **Run the application**:
```bash
streamlit run app.py
```

6. **Use the app**:
   - Select "LLM Provider (Gemini | OpenAI)" in sidebar
   - Paste your API key
   - Select an admin
   - Start asking questions!

## 📝 Example Queries

### Query 1: Homework Status
**Question**: "Which students haven't submitted their homework yet?"

**Expected Result** (for Grade 8 Admin):
```
The following students haven't submitted homework:
• Priya Patel (ID: S002)
• Ananya Singh (ID: S004)
• Kabir Verma (ID: S009)
```

### Query 2: Performance Analysis
**Question**: "Show me students who scored above 85"

**Expected Result**:
```
Students with scores above 85:
• Priya Patel - 92
• Ananya Singh - 88
• Saanvi Desai - 94
```

### Query 3: Statistical Query
**Question**: "What's the average quiz score?"

**Expected Result**:
```
The average quiz score for your students is 86.33
```

## 🔐 Role-Based Access Control Demo

### Example 1: Grade Admin (Mr. Rajesh Kumar)
- **Scope**: Grade 8, North Region
- **Access**: 6 students (all Grade 8 students in North)
- **Query**: "Which students haven't submitted homework?"
- **Result**: Shows 3 students from Grade 8, North only

### Example 2: Class Admin (Ms. Sneha Iyer)
- **Scope**: Grade 8, Class A, North Region
- **Access**: 3 students (only Grade 8, Class A in North)
- **Query**: "Which students haven't submitted homework?"
- **Result**: Shows 2 students from Grade 8, Class A only

**Security Verified**: Class Admin sees fewer students than Grade Admin, proving RBAC works!

## 🧪 Testing

Run automated tests (no API key required):
```bash
python test_system.py
```

Tests verify:
- ✅ Data loading
- ✅ Admin context retrieval
- ✅ Role-based filtering (Grade, Class, Region admins)
- ✅ Basic data queries
- ✅ Access control enforcement

## 🔧 Technical Stack

- **Python 3.8+**: Core language
- **Pandas**: Data manipulation and filtering
- **LangChain**: AI agent framework for query processing
- **Google Gemini 2.5 Flash**: Natural language understanding (FREE)
- **Streamlit**: Web interface

> **⚠️ Note on OpenAI Support**: While the system supports OpenAI GPT-3.5 as an alternative provider, all testing and development was done using Google Gemini 2.5 Flash (FREE) due to lack of OpenAI credits. OpenAI integration is implemented and should work, but results may vary and have not been extensively tested. We recommend using Gemini 2.5 Flash for reliable, tested performance.

## 💡 Design Decisions

### 1. Why Google Gemini 2.5 Flash?
- ✅ **Completely FREE**: 1,500 requests/day (perfect for demos and testing)
- ✅ **Latest Technology**: Google's newest AI model
- ✅ **Fast**: Optimized for speed
- ✅ **No Credit Card**: Free tier requires no payment info
- ✅ **Easy Setup**: Just get API key and go

**Alternative**: OpenAI GPT-3.5 is also supported but requires paid credits.

### 2. Why JSON over CSV?
- Better structure for nested data
- Easy to extend with new fields
- Native Python support
- Simpler for demo purposes

### 3. Why LangChain?
- Industry-standard framework
- Built-in pandas DataFrame agent
- Easy to extend to real databases
- Supports multiple LLM providers

### 4. Modular Architecture
- **data_access.py**: Handles all RBAC logic (easy to swap JSON for SQL)
- **query_processor.py**: AI query processing (provider-agnostic)
- **app.py**: UI layer (can be replaced with API)

## 📊 Sample Data

### Students (10 total)
- 6 students in Grade 8, North region
- 2 students in Grade 9, South region
- 2 students in Grade 7, East region

**Fields**: student_id, name, grade, class, region, homework_submitted, homework_date, quiz_score, quiz_date, upcoming_quiz, quiz_topic

### Admins (4 total)
- Grade Admin (Grade 8, North) → sees 6 students
- Class Admin (Grade 8, Class A, North) → sees 3 students
- Region Admin (North) → sees 6 students
- Grade Admin (Grade 9, South) → sees 2 students

## 🔄 Extending to Real Database

The code is modular and database-ready. To connect to PostgreSQL/MySQL:

```python
# In data_access.py
def __init__(self, db_connection):
    self.conn = db_connection
    self.students_df = pd.read_sql("SELECT * FROM students", self.conn)
    self.admins_df = pd.read_sql("SELECT * FROM admins", self.conn)
```

Only the `DataAccess.__init__` method needs modification. All other code remains the same!

## ✅ Requirements Checklist

### Core Requirements
- ✅ **Dataset**: JSON with student data (name, class, submission status, quiz scores, dates)
- ✅ **AI-Powered Queries**: Natural language processing with LangChain
- ✅ **Role-Based Access**: Admins only see data in their scope
- ✅ **Filtered Results**: Automatic data filtering based on admin role

### Bonus Features
- ✅ **Streamlit Interface**: Interactive web UI
- ✅ **Agent-Style Handling**: LangChain agent supports follow-ups
- ✅ **Modular Code**: Easy to connect to real database
- ✅ **Automated Tests**: Verify functionality without API calls

### Deliverables
- ✅ **GitHub-Ready Code**: Clean, documented, tested
- ✅ **README**: Setup steps and example queries
- ✅ **Working Demo**: Streamlit app with all features

## 🎓 Key Achievements

1. **Natural Language Understanding**: Handles various query formats
2. **Secure RBAC**: Three admin types with proper data isolation
3. **Production-Ready**: Clean code, tests, documentation
4. **Cost-Effective**: Uses FREE Gemini API (no OpenAI costs)
5. **Extensible**: Modular design for easy database integration

## 🚀 Running the Demo

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run tests (optional, no API key needed)
python test_system.py

# 3. Start the app
streamlit run app.py

# 4. In the browser:
- Select "Google Gemini (Free) | OpenAI (Paid)"
- Enter API key from: https://aistudio.google.com/app/apikey
- Select an admin (e.g., "Mr. Rajesh Kumar")
- Ask: "Which students haven't submitted homework?"
- See filtered results based on admin's access!
```


---

**Built for the Admin Panel Assignment**

**Key Decision**: Used Google Gemini 2.5 Flash API for free, testing and demos without any cost!
