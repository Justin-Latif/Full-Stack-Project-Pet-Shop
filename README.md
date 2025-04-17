# cse2102-spring25-Team22

Bryan Martinez, bam20007

Justin Latif, jul20018

Wilklein Millien, wim19005

Peter Pettino, pep20002

https://trello.com/b/mSqjwTcR/group-project

https://www.figma.com/proto/xBWzYtktJLqX2BXzHazgXw/Wireframe-Prototype?node-id=0-1&t=eF1r7ZBvd8oL2cop-1

# Backend Setup

1. Initialize DB:  
   `python backend/db_init.py`

2. Run locally:  
   `cd backend`
   `pip install -r requirements.txt`
   `flask run`

3. Run in Docker:  
   `docker build -t team22 .`
   `docker run -p 5000:5000 team22`

4. Test:  
   `cd backend`
   `pytest`
