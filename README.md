# SEF-Project starter repository Autumn 2025

## Brief Project Documentation
Add the required details as listed in the Project Specification

### Project Title
#### Outdoor Adventure & Hike Tracker Web Application

### Project Overview
The Outdoor Adventure & Hike Tracker is a web-based platform designed for outdoor enthusiasts, particularly those who enjoy mountain biking and bushwalking. The application allows users to record, share, and explore trail experiences. It aims to build a community where users can discover new trails, share photos and reviews, and receive personalised recommendations based on their activity history and preferences.

### Target User Group

 The primary users of this application are:

1. Outdoor adventure seekers, including hikers and mountain bikers.

2. Users who wish to track their trail activity and view others’ experiences.

3. Admin users responsible for moderation and content quality.

### Core Features
- **Trail Logging**: Users can add trail details including location, difficulty, distance, and type.

- **Photo Upload**: Users can attach images to their trail logs or reviews.

- **Rating & Reviews**: Users can rate trail difficulty and share insights via comments.

- **Trail Search & Filters**: Search by trail name or apply filters such as location, distance, and difficulty.

- **Personalised Recommendations**: Suggestions based on user preferences, past activities, and popular trails.

- **Achievement Badges**: Earn badges such as "First Hike Logged" or "Mountain Climber".

- **Trail Discovery**: Users can browse and explore trails without needing an account.

### User Access and Permissions
- **Guest Users**: Can view trail information, reviews, and ratings.
- **Registered Users**:
  - Add new trails.
  - Submit reviews and photos.
  - Manage personal profile (view activity history, achievements).
  - Receive trail recommendations.
  - Like/dislike reviews.

- **Admin Users**:
  - Approve or reject new trail submissions.
  - Review and moderate reported content (spam, offensive comments, etc.).
  - Manage user accounts (e.g., suspend users if necessary).
### Group Name: PAR Group-15



### Group Member List:
List the **names** and **Student ID** for each team member.

1. **Student 1**: Meerab Khan, Student Id: 22175817
2. **Student 2**: Vishwa Raval, Student Id: 22083462
3. **Student 3**: Favour Tom, Student Id: 22110922
4. **Student 4**: Chansi Chauhan, Student Id: 22138707
----  

### Installation and setup instructions.
Detail any relevant instructions that the marker will need to follow to set up your Django project for marking.

1.  **Clone the Repository**
   ```bash
   git clone <your-repo-url>
   cd <project-folder>
```
2. Create and activate Virtual environment
### macOS
```python
python3 -m venv .venv
source .venv/bin/activate
```
### Windows
```python
py -3 -m venv .venv
.venv\scripts\activate
```

3. Install Dependencies
```python
pip install -r requirements.txt
```
4. Set Up Database
```python
python manage.py makemigrations
python manage.py migrate
python populate_data.py
```
5. Start the Development Server
```python
python manage.py runserver
```
----

### Brief user guide for using the application.
#### Landing Page

- index.html

#### Main web pages and their purpose

- searchTrail.html
  - Purpose: lets users and admin search for trails and from there, select a trail to view the details on a separate page.
- addTrail.html
  - Purpose: allows registered users to add a trail to the website. When submitted, the trail is stored as pending trail.
- adminTrailApproval.html
  - Purpose: admins can edit submitted trails and either approve them, allowing it to display to other users, or disapprove.
----

#### User credentials and their associated roles.
Ensure that the passwords are listed in **plain text**. All users that you have created in your database **must** be included.

- John Doe:
  - Email: john@example.com
  - Password: john123
- Sarah Smith:
  - Email: sarah@example.com
  - Password: sarah123
- Admin User:
  - Email: admin@example.com
  - Password: admin123
----
