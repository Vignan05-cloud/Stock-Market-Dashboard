@echo off
echo ==========================================
echo Stock Market Dashboard Setup & Run Script
echo ==========================================

if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
) else (
    echo Virtual environment already exists.
)

echo Activating virtual environment...
call venv\Scripts\activate

echo Installing dependencies...
pip install -r requirements.txt

echo Starting Streamlit App...
streamlit run app.py

pause
