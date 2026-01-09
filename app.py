from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "secret123"

# ===================== DATABASE =====================
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///jobportal.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# ===================== MODELS =====================

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False)


class Job(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    description = db.Column(db.Text)
    salary = db.Column(db.String(50))
    location = db.Column(db.String(100))
    category = db.Column(db.String(100))
    company = db.Column(db.String(100))
    employer_id = db.Column(db.Integer)


class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    job_id = db.Column(db.Integer)


with app.app_context():
    db.create_all()

# ===================== ROUTES =====================

# -------- HOME / JOB LIST --------
@app.route("/")
def home():
    jobs = Job.query.all()
    return render_template("jobs.html", jobs=jobs)


# -------- REGISTER --------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = generate_password_hash(request.form["password"])
        role = request.form["role"]

        if User.query.filter_by(email=email).first():
            return "Email already registered. Please login."

        user = User(username=username, email=email, password=password, role=role)
        db.session.add(user)
        db.session.commit()

        return redirect("/login")

    return render_template("register.html")

# -------- LOGIN --------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):
            session["user_id"] = user.id
            session["role"] = user.role

            if user.role in ["admin", "employer"]:
                return redirect("/post_job")  
            else:
                return redirect("/")          
        return "Invalid email or password"

    return render_template("login.html")



# -------- LOGOUT --------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


# -------- POST JOB (ADMIN + EMPLOYER) --------
@app.route("/post_job", methods=["GET", "POST"])
def post_job():
    if session.get("role") not in ["admin", "employer"]:
        return redirect("/login")

    if request.method == "POST":
        job = Job(
            title=request.form["title"],
            description=request.form["description"],
            salary=request.form["salary"],
            location=request.form["location"],
            category=request.form["category"],
            company=request.form["company"],
            employer_id=session["user_id"]
        )
        db.session.add(job)
        db.session.commit()
        return redirect("/")

    return render_template("post_job.html")



# -------- APPLY JOB (JOBSEEKER ONLY) --------
@app.route("/apply/<int:job_id>")
def apply(job_id):
    if session.get("role") != "jobseeker":
        return redirect("/login")

    existing = Application.query.filter_by(
        user_id=session["user_id"],
        job_id=job_id
    ).first()

    if not existing:
        application = Application(
            user_id=session["user_id"],
            job_id=job_id
        )
        db.session.add(application)
        db.session.commit()

    return redirect("/")



# -------- ADMIN PANEL --------
@app.route("/admin")
def admin():
    if session.get("role") != "admin":
        return redirect("/login")

    users = User.query.all()
    jobs = Job.query.all()
    return render_template("admin.html", users=users, jobs=jobs)


# -------- ADMIN EDIT JOB --------
@app.route("/edit_job/<int:job_id>", methods=["GET", "POST"])
def edit_job(job_id):
    if session.get("role") != "admin":
        return redirect("/login")

    job = Job.query.get_or_404(job_id)

    if request.method == "POST":
        job.title = request.form["title"]
        job.description = request.form["description"]
        job.salary = request.form["salary"]
        job.location = request.form["location"]
        job.category = request.form["category"]
        job.company = request.form["company"]
        db.session.commit()
        return redirect("/admin")

    return render_template("edit_job.html", job=job)



# -------- ADMIN DELETE JOB --------
@app.route("/delete_job/<int:job_id>")
def delete_job(job_id):
    if session.get("role") != "admin":
        return redirect("/login")

    job = Job.query.get_or_404(job_id)
    db.session.delete(job)
    db.session.commit()
    return redirect("/admin")

# -------- ADMIN DELETE USER --------
@app.route("/delete_user/<int:user_id>")
def delete_user(user_id):
    if session.get("role") != "admin":
        return redirect("/login")

    user = User.query.get_or_404(user_id)

    # Optional safety: prevent deleting yourself
    if user.id == session.get("user_id"):
        return "Admin cannot delete their own account"

    db.session.delete(user)
    db.session.commit()
    return redirect("/admin")


# ===================== RUN =====================
if __name__ == "__main__":
    app.run(debug=True)
