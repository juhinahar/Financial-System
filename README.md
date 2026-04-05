# Finance Dashboard Backend API

A high-performance, logically structured backend built with **FastAPI**, **SQLModel**, and **SQLite**. This system provides comprehensive financial record management with robust **Role-Based Access Control (RBAC)**.

## 🚀 Features
- **User & Role Management**: Sign up, login, and admin-level role management.
- **Role-Based Access Control**:
  - `Viewer`: Can view dashboard summaries.
  - `Analyst`: Can view records and dashboard summaries, and create new records.
  - `Admin`: Full management access (CRUD on records, CRUD on users).
- **Financial Records**: Track income/expenses with categories, dates, and notes.
- **Dashboard Summary**: Aggregate data (Total Income, Expenses, Net Balance) with category-wise breakdown.
- **Modern Security**: JWT-based authentication and Bcrypt password hashing.
- **Built-in Documentation**: Auto-generated Swagger (OpenAPI) documentation.

## 🛠 Tech Stack
- **Framework**: FastAPI
- **Database (ORM)**: SQLModel (SQLAlchemy + Pydantic)
- **Authentication**: JWT (JSON Web Tokens)
- **Security**: Passlib (Bcrypt)
- **Storage**: SQLite (Local file persistence)

## 📁 Project Structure
```text
finance-backend/
├── app/
│   ├── api/             # API routes (Auth, Transactions, Dashboard)
│   ├── core/            # Security (JWT), Config, and Dependencies
│   ├── db/              # Database session & engine setup
│   ├── models/          # SQLModel definitions (User, Transaction)
│   └── main.py          # FastAPI application entry point
├── requirements.txt     # Dependencies
└── finance.db           # SQLite database (generated on first run)
```

## 🚥 Getting Started

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
uvicorn app.main:app --reload
```

### 3. API Documentation
Once running, visit: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to explore the interactive Swagger UI.

## 🔑 Key Assumptions & Logic
1. **Initial Admin**: The first user to signup is automatically assigned the `Admin` role. Subsequent signups default to `Viewer`.
2. **Access Control**: Role checks are performed via FastAPI dependencies (`RoleChecker`). This ensures that unauthorized users cannot even reach the business logic of restricted endpoints.
3. **Data Ownership**: Users can only see and manage their own financial records.
4. **Summary Aggregation**: The dashboard API performs real-time aggregation. For larger datasets, this could be optimized with caching or database-level views.

## 🛡 Security Note
For development, `JWT_SECRET_KEY` is set to a default value in `config.py`. In a production environment, this must be set via an environment variable.
