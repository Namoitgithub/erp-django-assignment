# ERP Backend - Django (साधे नमुना प्रोजेक्ट)

**हे प्रोजेक्ट एक साधे ERP backend आहे** — Departments, Employees, Projects, REST APIs आणि रोल-आधारित परवानग्या समाविष्ट.

## काय आहे
- Django models: Department, Employee, Project
- REST API (DRF) — ViewSets + routers
- रोल-आधारित परवानग्या (Admin / Manager / Employee)
- नमुना डेटासाठी `load_sample_data.py` स्क्रिप्ट
- SQLite डेटाबेस (डिफॉल्ट) — सॉफ्टवेयर तात्पुरते चालवण्यासाठी

## सुरुवात कशी करावी
1. व्हर्च्युअल एन्व्हायर्नमेंट तयार करा आणि अॅक्टिवेट करा:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate    # Windows
   ```
2. आवश्यक पॅकेज इंस्टॉल करा:
   ```bash
   pip install -r requirements.txt
   ```
3. माईग्रेशन करा आणि सर्व्हर चालवा:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
4. नमुना डेटा लोड करा (वैकल्पिक):
   ```bash
   python manage.py shell < load_sample_data.py
   ```
5. API endpoints:
   - `/api/departments/`
   - `/api/employees/`
   - `/api/projects/`
   - JWT tokens: `/api/token/` आणि `/api/token/refresh/` (Simple JWT)

## लक्षात घ्या
- `erp_project/settings.py` मध्ये SECRET_KEY बदलावे.
- हे एक साधे टेम्पलेट आहे — तुम्हाला आवश्यकतेनुसार बदल करा (pagination, CSV export, इत्यादी).

