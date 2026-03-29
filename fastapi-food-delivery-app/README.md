
----------------------------------------------------------------------------------------------------------------------------
FastAPI Food Delivery Backend
----------------------------------------------------------------------------------------------------------------------------
This project is a complete backend system built using FastAPI as part of internship training.

It demonstrates real-world API development including CRUD operations, workflows, and advanced querying.

----------------------------------------------------------------------------------------------------------------------------
Project Overview
----------------------------------------------------------------------------------------------------------------------------
The system simulates a Food Delivery Application where users can:

View menu items
Place orders
Add items to cart
Checkout orders
Search, filter, and sort items

----------------------------------------------------------------------------------------------------------------------------
Features Implemented
----------------------------------------------------------------------------------------------------------------------------
Day 1 – GET APIs
Home route
Get all menu items
Get item by ID
Menu summary
-----------------------
Day 2 – POST APIs & Validation
Order creation using Pydantic
Field validations (min_length, gt, le) 
-----------------------
Day 3 – Helper Functions
find_menu_item()
calculate_bill()
filter_menu_logic()
-----------------------
Day 4 – CRUD Operations
Add new menu item
Update item
Delete item
-----------------------
Day 5 – Multi-Step Workflow
Cart system
Add to cart
Remove from cart
Checkout system
-----------------------
Day 6 – Advanced APIs
Search functionality
Sorting
Pagination
Combined browse endpoint

----------------------------------------------------------------------------------------------------------------------------
Tech Stack
----------------------------------------------------------------------------------------------------------------------------
Python
FastAPI
Pydantic
Uvicorn

----------------------------------------------------------------------------------------------------------------------------
How to Run
----------------------------------------------------------------------------------------------------------------------------
1. Create Virtual Environment
python -m venv venv
2. Activate Environment
venv\Scripts\activate
3. Install Dependencies
pip install -r requirements.txt
4. Run Server
uvicorn main:app --reload
5. Open Swagger UI
http://127.0.0.1:8000/docs
API Testing

All endpoints were tested using Swagger UI.

Screenshots are included in the screenshots/ folder for all 20 tasks.

----------------------------------------------------------------------------------------------------------------------------
Project Structure
----------------------------------------------------------------------------------------------------------------------------
fastapi-food-delivery-app/
│
├── main.py
├── requirements.txt
├── README.md
└── screenshots/

----------------------------------------------------------------------------------------------------------------------------
Key Highlights
----------------------------------------------------------------------------------------------------------------------------
Proper API structuring
Clean route ordering
Input validation
Error handling
Real-world workflow implementation

----------------------------------------------------------------------------------------------------------------------------
Acknowledgement
Grateful for the learning opportunity at Innomatics Research Labs.
----------------------------------------------------------------------------------------------------------------------------
Author
----------------------------------------------------------------------------------------------------------------------------
Name: Ranganath G S
Course: BE
Internship: FastAPI Training