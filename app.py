from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "career_nest_secret_key"


# ==============================
# DATABASE CONNECTION
# ==============================

def get_db():
    conn = sqlite3.connect("portal.db")
    conn.row_factory = sqlite3.Row
    return conn


# ==============================
# CREATE DATABASE
# ==============================

def create_database():

    conn = get_db()

    # USERS TABLE
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    """)

    # JOBS TABLE
    conn.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            company TEXT NOT NULL,
            location TEXT NOT NULL,
            job_type TEXT NOT NULL,
            description TEXT NOT NULL
        )
    """)

    # APPLICATIONS TABLE
    conn.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            job_id INTEGER,
            name TEXT,
            email TEXT,
            phone TEXT,
            college TEXT,
            branch TEXT,
            skills TEXT,
            resume TEXT,
            cover_letter TEXT,
            status TEXT
        )
    """)

    conn.commit()

    # ==============================
    # 60 SAMPLE OPPORTUNITIES
    # ==============================

    sample_jobs = [

        ("Python Developer Intern", "TCS", "Hyderabad", "Internship",
         "Work on Python, Flask, SQL and backend development projects."),

        ("Web Development Intern", "Infosys", "Bangalore", "Internship",
         "Learn HTML, CSS, JavaScript and responsive web development."),

        ("Data Science Intern", "Wipro", "Chennai", "Internship",
         "Work with Python, Pandas, NumPy and data visualization."),

        ("AI ML Intern", "Microsoft", "Hyderabad", "Internship",
         "Work on artificial intelligence and machine learning projects."),

        ("Frontend Developer", "Tech Mahindra", "Pune", "Full Time",
         "Develop modern websites using HTML, CSS and JavaScript."),

        ("Python Developer", "Accenture", "Bangalore", "Full Time",
         "Develop backend applications using Python."),

        ("Data Analyst", "Deloitte", "Hyderabad", "Full Time",
         "Analyze data and create useful business reports."),

        ("Java Developer Intern", "Cognizant", "Chennai", "Internship",
         "Build Java applications and learn object-oriented programming."),

        ("UI UX Design Intern", "Adobe", "Remote", "Internship",
         "Design user-friendly interfaces and digital experiences."),

        ("Software Engineer", "Google", "Bangalore", "Full Time",
         "Work with a development team to build software applications."),

        ("Machine Learning Intern", "IBM", "Hyderabad", "Internship",
         "Build and evaluate machine learning models."),

        ("Data Science Intern", "Amazon", "Bangalore", "Internship",
         "Work on data science and analytics projects."),

        ("Python Intern", "Capgemini", "Pune", "Internship",
         "Python programming and software development internship."),

        ("Java Developer", "HCLTech", "Noida", "Full Time",
         "Develop enterprise applications using Java."),

        ("Cloud Computing Intern", "Oracle", "Hyderabad", "Internship",
         "Learn cloud technologies and services."),

        ("Cyber Security Intern", "Cisco", "Bangalore", "Internship",
         "Learn security concepts and cyber security tools."),

        ("React Developer Intern", "Zoho", "Chennai", "Internship",
         "Build frontend applications using React."),

        ("Backend Developer", "Freshworks", "Chennai", "Full Time",
         "Develop scalable backend applications."),

        ("AI Engineer", "NVIDIA", "Bangalore", "Full Time",
         "Work on artificial intelligence engineering projects."),

        ("Business Analyst Intern", "EY", "Hyderabad", "Internship",
         "Analyze business requirements and prepare reports."),

        ("Python Developer", "Deloitte", "Mumbai", "Full Time",
         "Develop Python applications and APIs."),

        ("Machine Learning Engineer", "Flipkart", "Bangalore", "Full Time",
         "Develop machine learning solutions."),

        ("Data Analyst Intern", "Paytm", "Noida", "Internship",
         "Analyze datasets and generate business insights."),

        ("Software Developer Intern", "LinkedIn", "Bangalore", "Internship",
         "Software development internship for students."),

        ("Full Stack Developer", "Razorpay", "Bangalore", "Full Time",
         "Build full stack web applications."),

        ("Java Intern", "Infosys", "Mysore", "Internship",
         "Learn Java development and software engineering."),

        ("Cloud Engineer", "Amazon", "Hyderabad", "Full Time",
         "Work with cloud infrastructure and services."),

        ("DevOps Intern", "Microsoft", "Bangalore", "Internship",
         "Learn DevOps, CI/CD and cloud technologies."),

        ("Data Engineer", "TCS", "Pune", "Full Time",
         "Build data pipelines and data systems."),

        ("AI Research Intern", "Google", "Bangalore", "Internship",
         "Explore artificial intelligence research."),

        ("Web Developer Intern", "Wipro", "Hyderabad", "Internship",
         "Develop websites and web applications."),

        ("Software Engineer Intern", "Amazon", "Chennai", "Internship",
         "Software engineering internship for students."),

        ("SQL Developer", "Accenture", "Pune", "Full Time",
         "Develop database applications using SQL."),

        ("Data Scientist", "IBM", "Bangalore", "Full Time",
         "Build data science and machine learning solutions."),

        ("Python Backend Intern", "Cognizant", "Hyderabad", "Internship",
         "Develop backend services using Python."),

        ("Mobile App Developer", "Tech Mahindra", "Pune", "Full Time",
         "Build Android and mobile applications."),

        ("Product Designer Intern", "Adobe", "Remote", "Internship",
         "Design digital products and user experiences."),

        ("Cloud Intern", "Oracle", "Hyderabad", "Internship",
         "Learn cloud computing and infrastructure."),

        ("Cyber Security Analyst", "Cisco", "Bangalore", "Full Time",
         "Monitor systems and analyze security threats."),

        ("React Developer", "Zoho", "Chennai", "Full Time",
         "Build modern React web applications."),

        ("AI Developer Intern", "NVIDIA", "Bangalore", "Internship",
         "Develop AI applications and models."),

        ("Business Analyst", "EY", "Hyderabad", "Full Time",
         "Analyze business processes and requirements."),

        ("Machine Learning Intern", "Flipkart", "Bangalore", "Internship",
         "Work on machine learning applications."),

        ("Software Developer", "Freshworks", "Chennai", "Full Time",
         "Develop software products and applications."),

        ("Data Analyst", "Paytm", "Noida", "Full Time",
         "Analyze business and customer data."),

        ("Full Stack Intern", "Razorpay", "Bangalore", "Internship",
         "Learn frontend and backend development."),

        ("Java Developer", "HCLTech", "Noida", "Full Time",
         "Develop Java-based enterprise applications."),

        ("Python Data Analyst", "Capgemini", "Pune", "Full Time",
         "Use Python and analytics tools to analyze data."),

        ("AI ML Engineer", "Microsoft", "Hyderabad", "Full Time",
         "Develop AI and machine learning solutions."),

        ("Web Developer", "TCS", "Bangalore", "Full Time",
         "Develop responsive websites and applications."),

        ("Python Flask Intern", "Infosys", "Hyderabad", "Internship",
         "Build Flask web applications using Python."),

        ("Cloud Developer Intern", "Oracle", "Bangalore", "Internship",
         "Learn cloud development and deployment."),

        ("Data Visualization Intern", "Deloitte", "Mumbai", "Internship",
         "Create dashboards and visual reports."),

        ("Frontend Engineer", "Google", "Bangalore", "Full Time",
         "Create modern frontend experiences."),

        ("Java Software Engineer", "Cognizant", "Pune", "Full Time",
         "Develop Java software applications."),

        ("AI Intern", "IBM", "Hyderabad", "Internship",
         "Explore artificial intelligence technologies."),

        ("Cyber Security Engineer", "Cisco", "Pune", "Full Time",
         "Develop and maintain security solutions."),

        ("React Frontend Intern", "Freshworks", "Chennai", "Internship",
         "Develop React interfaces and components."),

        ("Data Science Trainee", "Wipro", "Bangalore", "Internship",
         "Learn data science and machine learning."),

        ("Software Testing Intern", "Tech Mahindra", "Hyderabad", "Internship",
         "Learn software testing and quality assurance."),

        ("DevOps Engineer", "Amazon", "Bangalore", "Full Time",
         "Work with deployment and cloud infrastructure."),

        ("UI Designer", "Adobe", "Remote", "Full Time",
         "Create user interfaces and digital experiences.")

    ]

    # Add opportunities until there are at least 60
    current_count = conn.execute(
        "SELECT COUNT(*) FROM jobs"
    ).fetchone()[0]

    if current_count < 60:

        existing_titles = {
            row["title"]
            for row in conn.execute("SELECT title FROM jobs").fetchall()
        }

        for job in sample_jobs:

            if current_count >= 60:
                break

            if job[0] not in existing_titles:

                conn.execute("""
                    INSERT INTO jobs
                    (title, company, location, job_type, description)
                    VALUES (?, ?, ?, ?, ?)
                """, job)

                current_count += 1

    conn.commit()
    conn.close()


# ==============================
# HOME
# ==============================

@app.route("/")
def home():

    conn = get_db()

    job_count = conn.execute(
        "SELECT COUNT(*) FROM jobs"
    ).fetchone()[0]

    internship_count = conn.execute(
        "SELECT COUNT(*) FROM jobs WHERE job_type='Internship'"
    ).fetchone()[0]

    company_count = conn.execute(
        "SELECT COUNT(DISTINCT company) FROM jobs"
    ).fetchone()[0]

    conn.close()

    return render_template(
        "index.html",
        job_count=job_count,
        internship_count=internship_count,
        company_count=company_count
    )


# ==============================
# REGISTER
# ==============================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        role = request.form["role"]

        conn = get_db()

        try:

            conn.execute("""
                INSERT INTO users
                (name, email, password, role)
                VALUES (?, ?, ?, ?)
            """, (name, email, password, role))

            conn.commit()

        except sqlite3.IntegrityError:

            conn.close()
            return "Email already registered!"

        conn.close()

        return redirect("/login")

    return render_template("register.html")


# ==============================
# LOGIN
# ==============================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()

        user = conn.execute("""
            SELECT * FROM users
            WHERE email = ? AND password = ?
        """, (email, password)).fetchone()

        conn.close()

        if user:

            session["user_id"] = user["id"]
            session["name"] = user["name"]
            session["role"] = user["role"]

            return redirect("/jobs")

        return "Invalid email or password"

    return render_template("login.html")


# ==============================
# FIND JOBS
# ==============================

@app.route("/jobs")
def jobs():

    search = request.args.get("search", "").strip()
    location = request.args.get("location", "").strip()
    job_type = request.args.get("job_type", "").strip()

    conn = get_db()

    query = """
        SELECT * FROM jobs
        WHERE 1=1
    """

    values = []

    if search:

        query += """
            AND (
                title LIKE ?
                OR company LIKE ?
                OR description LIKE ?
                OR location LIKE ?
            )
        """

        value = "%" + search + "%"

        values.extend([
            value,
            value,
            value,
            value
        ])

    if location:

        query += " AND location LIKE ?"

        values.append("%" + location + "%")

    if job_type:

        query += " AND job_type = ?"

        values.append(job_type)

    query += " ORDER BY id DESC"

    jobs_list = conn.execute(
        query,
        values
    ).fetchall()

    conn.close()

    return render_template(
        "jobs.html",
        jobs=jobs_list,
        search=search,
        location=location,
        job_type=job_type
    )


# ==============================
# POST JOB
# ==============================

@app.route("/post-job", methods=["GET", "POST"])
def post_job():

    if "user_id" not in session:
        return redirect("/login")

    if request.method == "POST":

        title = request.form["title"]
        company = request.form["company"]
        location = request.form["location"]
        job_type = request.form["job_type"]
        description = request.form["description"]

        conn = get_db()

        conn.execute("""
            INSERT INTO jobs
            (title, company, location, job_type, description)
            VALUES (?, ?, ?, ?, ?)
        """, (
            title,
            company,
            location,
            job_type,
            description
        ))

        conn.commit()
        conn.close()

        return redirect("/jobs")

    return render_template("post_job.html")


# ==============================
# APPLY
# ==============================

@app.route("/apply/<int:job_id>", methods=["GET", "POST"])
def apply(job_id):

    if "user_id" not in session:
        return redirect("/login")

    conn = get_db()

    job = conn.execute("""
        SELECT * FROM jobs
        WHERE id = ?
    """, (job_id,)).fetchone()

    if not job:

        conn.close()
        return "Opportunity not found"

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        college = request.form["college"]
        branch = request.form["branch"]
        skills = request.form["skills"]
        resume = request.form["resume"]
        cover_letter = request.form["cover_letter"]

        student_id = session["user_id"]

        existing = conn.execute("""
            SELECT * FROM applications
            WHERE student_id = ?
            AND job_id = ?
        """, (student_id, job_id)).fetchone()

        if existing:

            conn.close()

            return """
            <h2>You have already applied for this opportunity.</h2>
            <a href="/jobs">Back to opportunities</a>
            """

        conn.execute("""
            INSERT INTO applications
            (
                student_id,
                job_id,
                name,
                email,
                phone,
                college,
                branch,
                skills,
                resume,
                cover_letter,
                status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            student_id,
            job_id,
            name,
            email,
            phone,
            college,
            branch,
            skills,
            resume,
            cover_letter,
            "Applied"
        ))

        conn.commit()
        conn.close()

        return render_template(
            "apply.html",
            job=job,
            submitted=True
        )

    conn.close()

    return render_template(
        "apply.html",
        job=job,
        submitted=False
    )


# ==============================
# LOGOUT
# ==============================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# ==============================
# RUN
# ==============================

if __name__ == "__main__":

    create_database()

    app.run(debug=True)