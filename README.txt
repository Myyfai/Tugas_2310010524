
AppKlinik - Simple
Files:
- main.ui, main.py : main menu and launcher
- form_*.ui : input forms matching provided image
- *.py : handlers using PySide6 + mysql-connector (create_klinik.get_conn used for connection)
- db_klinik.sql : database schema

Setup:
1. Import DB: mysql -u root -p < db_klinik.sql
2. Install: pip install PySide6 mysql-connector-python
3. Run: python main.py
Notes:
- Default DB connection expects user=root and empty password; change in create_klinik.py if needed.
