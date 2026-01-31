## Expense Management System

This Project is expense management system that consists of a streamlit frontend applicaton and a FastAPI backend server.

### Project Structure
- **Frontend/**: Contains the streamlit application code.
- **Backend/**:
Contains the FastAPI backend server code.
- **Tests/**:
Contains the test cases for both frontend and backend.
- **requirements.txt**:
Lists the required python packages.
- **README.md**:Provides an overview and instructions for the project

### Setup Instructions
1. **Clone the repository**:
```bash
git clone https://github.com/yourusername/expense-management-system
cd expense-management-system
```
2. **Install dependencies:**:
```commandline
pip install -r requirements.txt
```

3. **Run the FastAPI server:**:
```
commandline
uvicorn server.server:app --reload
```
4. **Run the Streamlit app:**: 
```commandline
streamlit run Frontend/home.py
```

