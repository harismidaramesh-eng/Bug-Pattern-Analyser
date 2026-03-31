# Bug Pattern Analyzer System

A comprehensive web application for tracking, analyzing, and visualizing bug reports. This enterprise-grade system helps identify recurring issues, track trends, and manage bugs across different modules in your application.

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)

---

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [API Endpoints](#-api-endpoints)
- [Configuration](#-configuration)
- [Database Schema](#-database-schema)
- [Advanced Features](#-advanced-features)
- [Screenshots](#-screenshots)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

### Core Features
- **Bug Submission Form**: Simple, intuitive interface for reporting bugs with auto-detection
- **Auto Tagging**: Intelligent keyword detection for module and severity classification
- **Bug Dashboard**: Comprehensive analytics with real-time data visualization
- **Bug List**: Browse all bugs with advanced filtering and search capabilities
- **Data Analysis**: Identify patterns, trends, and recurring issues

### Advanced Features
- **Module Auto-Detection**: Automatically categorize bugs based on description keywords
- **Severity Auto-Suggestion**: Smart severity level prediction
- **Trend Analysis**: Track bug submissions over time (30-day view)
- **Keyword Analysis**: Identify most frequently mentioned issues
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices

### Analytics
- Bar charts for bug distribution by module
- Pie charts for severity level breakdown
- Line charts for temporal trends
- Top recurring keywords visualization
- Comprehensive statistics dashboard

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|------------|
| **Backend** | Python Flask 2.3.3 |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |
| **Database** | SQLite3 |
| **Visualization** | Chart.js 3.9.1 |
| **Data Analysis** | Python Collections, Pandas 2.0.3 |
| **Styling** | Custom CSS with modern design |

---

## 📁 Project Structure

```
bug-analyzer/
│
├── app.py                    # Main Flask application
├── models.py                 # Database models and operations
├── analysis.py              # Analysis engine and algorithms
├── database.db              # SQLite database (auto-generated)
│
├── templates/
│   ├── base.html            # Base template with navigation
│   ├── index.html           # Bug submission form
│   ├── dashboard.html       # Analytics dashboard
│   └── bugs.html            # Bug list with filters
│
├── static/
│   ├── css/
│   │   └── style.css        # Main stylesheet
│   └── js/
│       └── script.js        # Client-side JavaScript
│
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- A modern web browser

### Step 1: Clone or Download the Project

```bash
cd bug-analyzer
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Initialize the Database

The database is automatically initialized when you first run the application. No manual setup required!

### Step 5: Run the Application

```bash
python app.py
```

The application will be available at: **http://localhost:5000**

---

## 📖 Usage

### Submitting a Bug

1. Navigate to the **Report Bug** page
2. Fill in the bug form:
   - **Title**: Brief summary of the issue
   - **Description**: Detailed explanation with steps to reproduce
   - **Module** (Optional): Select from UI, Backend, Database, API, or let the system auto-detect
   - **Severity** (Optional): Select Low/Medium/High, or let the system suggest
3. Click **Submit Bug Report**
4. View confirmation message with bug ID

### Viewing Bugs

1. Navigate to the **Bug List** page
2. Use filters to narrow down results:
   - Filter by **Module**
   - Filter by **Severity**
   - Combine multiple filters
3. View bug details in the table format
4. See timestamp and description preview

### Analyzing Trends

1. Navigate to the **Dashboard**
2. View real-time statistics:
   - Total bug count
   - High/Medium/Low severity breakdown
   - Bugs by module (bar chart)
   - Severity distribution (pie chart)
   - Bug trends over last 30 days (line chart)
   - Top recurring keywords

---

## 🔌 API Endpoints

### Form Submission
```
POST /submit
Form data:
  - title (required)
  - description (required)
  - module (optional, auto-detected if omitted)
  - severity (optional, auto-suggested if omitted)

Response: { success: true, message: "...", bug_id: 123 }
```

### Get Statistics
```
GET /api/stats
Response: { total_bugs, module_distribution, severity_distribution, trends, common_bugs, ... }
```

### View Pages
- `GET /` - Bug submission form
- `GET /bugs` - Bug list with filtering
- `GET /bugs?module=UI` - Filtered by module
- `GET /bugs?severity=High` - Filtered by severity
- `GET /dashboard` - Analytics dashboard

---

## ⚙️ Configuration

### Database Configuration
The application uses SQLite by default. To customize:

Edit `models.py`:
```python
DB_PATH = 'database.db'  # Change database location
```

### Flask Configuration
Edit `app.py`:
```python
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0  # Cache settings
app.run(debug=True, host='0.0.0.0', port=5000)  # Debug and port settings
```

### Auto-Detection Keywords
To customize module and severity detection, edit `analysis.py`:

```python
MODULE_KEYWORDS = {
    'UI': ['button', 'click', 'display', ...],
    'Backend': ['server', 'api', 'request', ...],
    # ... add or modify keywords
}
```

---

## 🗄 Database Schema

### bugs Table
```sql
CREATE TABLE bugs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    module TEXT NOT NULL,
    severity TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
```

**Fields:**
- `id`: Unique bug identifier
- `title`: Brief bug summary (indexed for search)
- `description`: Detailed bug description
- `module`: Affected module (UI, Backend, Database, API, General)
- `severity`: Bug severity (Low, Medium, High)
- `timestamp`: Submission date and time (auto-generated)

---

## 🚀 Advanced Features

### Auto-Detection Algorithm

#### Module Detection
The system analyzes description keywords against a predefined keyword map:
- **UI**: button, click, display, render, interface, visual, layout, css, style
- **Backend**: server, api, request, response, endpoint, service, auth, session, logic
- **Database**: database, db, query, sql, table, data, record, connection, schema
- **API**: api, rest, endpoint, request, response, json, xml, protocol, http

### Severity Suggestion Algorithm
- **High**: crash, error, critical, fail, broken, blocked, urgent, loss, corrupt
- **Medium**: issue, problem, bug, slow, delay, incorrect, missing, unexpected
- **Low**: typo, minor, cosmetic, formatting, small, trivial

### Analytics Features
- **Trend Analysis**: Tracks bug submissions over the last 30 days
- **Pattern Recognition**: Identifies most frequently mentioned keywords
- **Distribution Analysis**: Shows module and severity breakdowns
- **Recurring Issues**: Highlights bugs that mention similar problems

---

## 📸 Screenshots

### Home Page - Bug Submission
```
┌─────────────────────────────────────────────┐
│  🐛 Bug Analyzer  | Report Bug | Dashboard  │
├─────────────────────────────────────────────┤
│                                             │
│  Report a Bug                               │
│  Help us improve by reporting issues        │
│                                             │
│  ┌─────────────────────────────────────┐   │
│  │ Bug Title: _____________________    │   │
│  │ Description: __________________    │   │
│  │ Module:  [Auto-Detect ▼]          │   │
│  │ Severity: [Auto-Detect ▼]         │   │
│  │ [Submit]  [Clear]                  │   │
│  └─────────────────────────────────────┘   │
│                                             │
└─────────────────────────────────────────────┘
```

### Dashboard - Analytics View
```
┌─────────────────────────────────────────────┐
│                                             │
│  Total: 24 │ High: 5 │ Medium: 12 │ Low: 7 │
│                                             │
│  ┌──────────────┐  ┌──────────────┐        │
│  │Bugs/Module   │  │Severity %    │        │
│  │ ██ UI:    8  │  │ 🔴 High: 21% │        │
│  │ ██ Backend: 9│  │ 🟡 Med: 50%  │        │
│  │ ██ DB:     5 │  │ 🟢 Low: 29%  │        │
│  │ ██ API:    2 │  └──────────────┘        │
│  └──────────────┘                          │
│                                             │
│  Top Keywords: [crash] [error] [ui]        │
│                                             │
└─────────────────────────────────────────────┘
```

### Bug List - Table View
```
┌─────────────────────────────────────────────┐
│ Filter: Module [▼] | Severity [▼] | Clear  │
├─────────────────────────────────────────────┤
│ #1   Button not responsive    UI    🔴High │
│ #2   Database query timeout   DB    🟡Med  │
│ #3   Typo in label           UI    🟢Low   │
│ #4   API returns 500 error   API    🔴High │
└─────────────────────────────────────────────┘
```

---

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🔗 Useful Links

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Chart.js Documentation](https://www.chartjs.org/)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
- [Pandas Documentation](https://pandas.pydata.org/docs/)

---

## ❓ FAQ

**Q: Can I run this on a production server?**
A: Yes! For production, use a WSGI server like Gunicorn and set `debug=False`. Configure a proper database connection.

**Q: How do I backup my bugs?**
A: Simply backup the `database.db` file. SQLite is a file-based database, making backups straightforward.

**Q: Can I customize the auto-detection keywords?**
A: Yes! Edit the `MODULE_KEYWORDS` and `SEVERITY_KEYWORDS` dictionaries in `analysis.py`.

**Q: What's the maximum number of bugs the system can handle?**
A: SQLite can handle millions of records. For very large datasets (100M+ bugs), consider migrating to PostgreSQL.

---

## 📞 Support

For issues, questions, or suggestions, please open an issue on the GitHub repository.

---

**Happy Bug Tracking! 🎉**
