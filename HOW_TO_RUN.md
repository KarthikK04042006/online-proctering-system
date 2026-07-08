cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python migrate_database.py
python main.py
create new trminal
cd frontend
npm install
npm run dev
