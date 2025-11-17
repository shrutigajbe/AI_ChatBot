# AI_ChatBot: A Full-Stack Conversational AI

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Pipenv](https://img.shields.io/badge/Pipenv-2024-yellow.svg)
![Supabase](https://img.shields.io/badge/Supabase-3FCF8E.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

A sophisticated, full-stack AI chatbot application featuring a modern frontend, a robust backend, user authentication, and a cloud-hosted database. This project demonstrates a complete integration of various technologies to create a seamless and intelligent conversational experience.

---

## 🌟 Features

- **Interactive Frontend**: A clean and responsive user interface for real-time conversations.
- **Powerful Backend**: A scalable API built with [**FastAPI**] to handle requests and logic.
- **AI-Powered**: Leverages a state-of-the-art language model (e.g., OpenAI's GPT) for intelligent responses.
- **User Authentication**: Secure user sign-up and login functionality.
- **Cloud Database**: Utilizes [**Supabase**] for efficient and reliable data storage and management.

---

## 🛠️ Tech Stack

This application is built with a modern and powerful stack.

| Component | Technology |
| :--- | :--- |
| **Frontend** | [**Streamlit, React**] |
| **Backend** | [**FastAPI**] |
| **AI Model** | [**OpenAI API**] |
| **Database** | [**Supabase**] (PostgreSQL) |
| **Language** | Python |
| **Dependency Management** | Pipenv |

---

## 📁 Project Structure
AI_ChatBot/
├── pages/
│ └── 1_frontend.py # Frontend application logic
├── .env.example # Template for environment variables
├── ai.py # Core AI integration logic
├── auth_ui.py # User authentication UI components
├── backend.py # Backend API server
├── supabase.client.py # Database client and setup
├── Pipfile # Pipenv dependency file
├── Pipfile.lock # Locked dependency versions
└── README.md # This file


---

## 🚀 Setup and Installation

To get this project running on your local machine, follow these steps carefully.

### Prerequisites

-   **Python 3.8+**: Ensure you have Python installed.
-   **Pipenv**: For managing project dependencies. Install it with:
    ```bash
    pip install pipenv
    ```
-   **Supabase Account**: You'll need a free Supabase account and project to connect to the database.

### Installation

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/shrutigajbe/AI_ChatBot.git
    cd AI_ChatBot
    ```

2.  **Set Up Environment Variables**:
    -   Create a file named `.env` in the root directory of the project.
    -   Copy the contents from `.env.example` into your new `.env` file.
    -   Fill in the `.env` file with your actual API keys and credentials:
        ```ini
        # Get these from your Supabase project settings
        SUPABASE_URL=YOUR_SUPABASE_PROJECT_URL
        SUPABASE_KEY=YOUR_SUPABASE_ANON_KEY

        # Get this from your OpenAI account
        OPENAI_API_KEY=YOUR_OPENAI_API_KEY
        ```

3.  **Install Dependencies**:
    Use Pipenv to create a virtual environment and install all required packages.
    ```bash
    pipenv install
    ```

4.  **Activate the Virtual Environment**:
    ```bash
    pipenv shell
    ```

---

## 💻 Usage

Once the setup is complete, you can run the application.

1.  **Start the Backend Server**:
    In your activated Pipenv shell, run the backend server.
    ```bash
    python backend.py
    ```
    The API will typically be available at `http://127.0.0.1:8000`.

2.  **Launch the Frontend**:
    Open a **new terminal**, activate the Pipenv shell again (`pipenv shell`), and run the frontend.
    ```bash
    streamlit run pages/1_frontend.py
    ```

3.  **Access the Application**:
    Open your web browser and navigate to the local URL provided by your frontend (usually `http://localhost:8501` for Streamlit). You can now sign up, log in, and start chatting with the AI!

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.