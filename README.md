# Project Management System - Backend

A scalable RESTful API built with **Node.js**, **Express.js**, and **MongoDB** for managing users, projects, and tasks. The backend provides secure authentication, authorization, CRUD operations, filtering, pagination, and validation for the Project Management System.

## 🚀 Features

- JWT Authentication
- Role-Based Authorization
- Secure Password Hashing (bcrypt)
- User Management
- Project Management
- Task Management
- CRUD APIs
- Search & Filtering
- Pagination
- Request Validation
- Error Handling Middleware
- MongoDB Integration
- RESTful API Architecture
- Environment Configuration

## 🛠️ Tech Stack

- Node.js
- Express.js
- MongoDB
- Mongoose
- JWT (jsonwebtoken)
- bcryptjs
- Express Validator
- dotenv
- CORS

## 📂 Project Structure

```
config/
controllers/
middleware/
models/
routes/
utils/
server.js
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/ameenmoossa/ProBackend.git
```

Navigate to the project:

```bash
cd ProBackend
```

Install dependencies:

```bash
npm install
```

Create a `.env` file:

```env
PORT=5000
MONGO_URI=your_mongodb_connection_string
JWT_SECRET=your_jwt_secret
JWT_EXPIRE=7d
```

Start the development server:

```bash
npm run dev
```

or

```bash
npm start
```

## 📡 API Modules

### Authentication

- Login
- JWT Token Generation
- Protected Routes

### Users

- Create User
- Get All Users

### Projects

- Create Project
- Get Projects
- Update Project
- Delete Project

### Tasks

- Create Task
- Assign Task
- Update Task Status
- Get Tasks
- Filter Tasks
- Delete Task

## 🔒 Security

- Password hashing using bcrypt
- JWT Authentication
- Protected Routes
- Input Validation
- Environment Variables
- Error Handling

## 🌐 Frontend Repository

Frontend Repository:

https://github.com/ameenmoossa/Pro

