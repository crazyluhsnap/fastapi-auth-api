# 🔐 FastAPI Auth API

A RESTful Authentication API built using **FastAPI** and **Supabase Authentication**.

This project demonstrates user authentication using JWT tokens with secure signup, login, protected routes, and logout functionality.

---

## 🚀 Features

- ✅ User Signup
- ✅ User Login
- ✅ JWT Authentication
- ✅ Protected Route (`/auth/me`)
- ✅ User Logout
- ✅ Request Validation using Pydantic
- ✅ Interactive API Documentation (Swagger UI)
- ✅ Environment Variable Configuration

---

## 🛠️ Tech Stack

- FastAPI
- Supabase Authentication
- Pydantic
- Uvicorn
- Python Dotenv

---

## 📂 Project Structure

```
fastapi-auth-api/
│
├── app.py
├── supabase_client.py
├── .env
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/crazyluhsnap/fastapi-auth-api.git
cd fastapi-auth-api
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file.

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_anon_key
```

---

## ▶️ Run the Project

```bash
uvicorn app:app --reload
```

Visit

```
http://127.0.0.1:8000/docs
```

for Swagger UI.

---

## 📖 API Endpoints

<img width="1264" height="448" alt="image" src="https://github.com/user-attachments/assets/7f4bc59e-113b-474d-8009-5f0640b86ac1" />


---

## 🧪 Testing

All endpoints can be tested using the built-in Swagger UI.

```
http://127.0.0.1:8000/docs
```

---

## 📸 Screenshots

### Swagger Home Page
<img width="1288" height="582" alt="image" src="https://github.com/user-attachments/assets/af472b08-b4f4-45ea-993c-610e243deb53" />

### Sign Up
<img width="1031" height="587" alt="image" src="https://github.com/user-attachments/assets/a835759e-337f-4321-9dbe-61c24e498aed" />

### Login
<img width="1256" height="546" alt="image" src="https://github.com/user-attachments/assets/777b3259-746f-40b0-8d81-ab6e57737dca" />

### Authentication
<img width="1259" height="540" alt="image" src="https://github.com/user-attachments/assets/16c03187-28a5-4b43-8397-e49507f5f9ae" />

### Logout
<img width="1241" height="532" alt="image" src="https://github.com/user-attachments/assets/3a8cfb1b-b933-481e-ad64-42c0f2dc1b72" />


---
