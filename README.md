# Flask MongoDB Atlas Application

## Project Overview

This project is a simple Flask web application that demonstrates:

* A REST API endpoint that returns JSON data stored in a backend file.
* A frontend form for collecting user information.
* Storing submitted data in MongoDB Atlas.
* Redirecting to a success page after successful data submission.
* Displaying error messages on the same page if submission fails.

---

## Features

* Flask-based web application
* REST API (`/api`) returning JSON data
* Reads data from a backend JSON file
* HTML form for user input
* MongoDB Atlas database integration
* Success page after successful submission
* Error handling without redirection
* Simple and responsive UI using HTML and CSS

---

## Project Structure

```text
flastapp/
│── app.py
│── data.json
│── requirements.txt
│── README.md
│
├── static/
│   └── style.css
│
└── templates/
    ├── index.html
    └── success.html
```

---

## Technologies Used

* Python 3
* Flask
* MongoDB Atlas
* PyMongo
* HTML5
* CSS3
* JSON

---

## Prerequisites

Before running the project, make sure you have:

* Python 3.x installed
* Git installed
* MongoDB Atlas account
* VS Code (recommended)

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/flastapp.git
```

### 2. Navigate to the project directory

```bash
cd flastapp
```

### 3. Create a virtual environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configure MongoDB Atlas

Open `app.py` and replace the MongoDB connection string with your own MongoDB Atlas URI.

Example:

```python
MONGO_URI = "your_mongodb_atlas_connection_string"
```

---

## Run the Application

```bash
python app.py
```

The application will start at:

```text
http://127.0.0.1:5000
```

---

## API Endpoint

### GET /api

Returns a JSON list read from the backend file.

Example Response

```json
[
  {
    "id": 1,
    "name": "John"
  },
  {
    "id": 2,
    "name": "Alice"
  }
]
```

---

## Form Submission

The homepage contains a form where users can submit their information.

### On Success

* Data is inserted into MongoDB Atlas.
* User is redirected to the success page.
* Message displayed:

```text
Data submitted successfully
```

### On Failure

* The user remains on the same page.
* The error message is displayed without redirection.

---

## Requirements

Install all required packages using:

```bash
pip install -r requirements.txt
```

Example packages:

* Flask
* pymongo
* dnspython

---

## Future Improvements

* Input validation
* User authentication
* Update and Delete operations
* Search functionality
* Bootstrap responsive design
* Docker support
* Unit testing

---

## Author

**Abhijeet Patel**

B.Tech Graduate | DevOps & Site Reliability Engineering & Production Support Engineer

GitHub: https://github.com/abhijeetpatel-06
