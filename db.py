import os

from sqlalchemy import JSON, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

engine = create_engine(os.getenv("DATABASE_URL", "sqlite:///devmap.db"), connect_args={"check_same_thread": False})

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(unique=True, index=True)
    password_hash: Mapped[str]

class Developer(Base):
    __tablename__ = "developers"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    city: Mapped[str]
    lat: Mapped[float]
    lng: Mapped[float]
    skills: Mapped[list] = mapped_column(JSON)
    years: Mapped[int]
    product: Mapped[str]
    is_private: Mapped[bool]  # private builders are highlighted on the map
    github_url: Mapped[str | None]

# SEED = [  # fictional sample data
#     ("Asha Raman", "Chennai", 13.08, 80.27, ["python", "fastapi", "llm", "postgresql"], 2, "AI support desk", True),
#     ("Lukas Weber", "Berlin", 52.52, 13.40, ["go", "kubernetes", "aws"], 6, "Deploy monitor", False),
#     ("Maria Silva", "Sao Paulo", -23.55, -46.63, ["react", "typescript", "node"], 4, "Clinic booking app", True),
#     ("Kenji Sato", "Tokyo", 35.68, 139.69, ["python", "pytorch", "computer vision"], 5, "Shelf scanner", True),
#     ("Amara Okafor", "Lagos", 6.52, 3.38, ["python", "django", "payments"], 3, "Invoice tool", False),
#     ("Noah Kim", "San Francisco", 37.77, -122.42, ["rust", "llm", "vector databases"], 7, "Code search engine", True),
# ]

SEED = [  # fictional sample data
    ("Aarav Sharma", "Bengaluru", 12.97, 77.59, ["python", "django", "postgresql"], 3, "AI recruitment platform", True),
    ("Priya Reddy", "Hyderabad", 17.38, 78.49, ["java", "spring boot", "mysql"], 4, "Banking application", True),
    ("Rahul Verma", "Mumbai", 19.08, 72.88, ["react", "node", "mongodb"], 5, "E-commerce platform", False),
    ("Sneha Iyer", "Chennai", 13.08, 80.27, ["python", "fastapi", "llm"], 2, "AI support desk", True),
    ("Arjun Mehta", "Delhi", 28.61, 77.21, ["go", "docker", "kubernetes"], 6, "Cloud deployment tool", True),
    ("Kavya Nair", "Kochi", 9.93, 76.27, ["javascript", "react", "firebase"], 3, "Travel booking app", False),
    ("Vikram Singh", "Pune", 18.52, 73.86, ["java", "microservices", "aws"], 7, "Payment gateway", True),
    ("Ananya Das", "Kolkata", 22.57, 88.36, ["python", "pytorch", "tensorflow"], 4, "Medical image classifier", True),
    ("Rohan Patel", "Ahmedabad", 23.02, 72.57, ["php", "laravel", "mysql"], 3, "Inventory management", False),
    ("Meera Krishnan", "Coimbatore", 11.02, 76.96, ["python", "flask", "redis"], 2, "Smart attendance system", True),

    ("Aditya Rao", "Bengaluru", 12.96, 77.60, ["rust", "linux", "aws"], 5, "Cloud monitoring tool", True),
    ("Divya Menon", "Chennai", 13.06, 80.25, ["react", "typescript", "node"], 4, "Healthcare dashboard", False),
    ("Karan Malhotra", "Delhi", 28.63, 77.22, ["python", "machine learning", "sql"], 6, "Fraud detection system", True),
    ("Ishita Shah", "Mumbai", 19.07, 72.87, ["java", "spring boot", "kafka"], 3, "Stock trading platform", True),
    ("Manoj Kumar", "Hyderabad", 17.40, 78.48, ["c++", "python", "opencv"], 5, "Face recognition system", False),
    ("Pooja Kulkarni", "Pune", 18.53, 73.85, ["python", "django", "postgresql"], 4, "Employee management", True),
    ("Siddharth Bose", "Kolkata", 22.58, 88.35, ["go", "grpc", "docker"], 6, "Microservice framework", True),
    ("Neha Joshi", "Jaipur", 26.91, 75.79, ["react", "nextjs", "mongodb"], 2, "Online learning platform", False),
    ("Varun Shetty", "Mangaluru", 12.91, 74.86, ["python", "fastapi", "redis"], 3, "Real-time analytics", True),
    ("Aditi Chawla", "Gurugram", 28.46, 77.03, ["java", "spring boot", "aws"], 5, "Logistics management", True),

    ("Nikhil Bansal", "Noida", 28.54, 77.39, ["python", "llm", "langchain"], 2, "AI chatbot", True),
    ("Swathi Rao", "Visakhapatnam", 17.69, 83.22, ["javascript", "react", "node"], 3, "Job portal", False),
    ("Deepak Sinha", "Lucknow", 26.85, 80.95, ["java", "hibernate", "mysql"], 4, "University management", True),
    ("Ritika Gupta", "Indore", 22.72, 75.86, ["python", "pandas", "scikit-learn"], 3, "Sales forecasting", True),
    ("Harish Kumar", "Bengaluru", 12.98, 77.57, ["kubernetes", "terraform", "aws"], 8, "Infrastructure automation", True),
    ("Sanjana Pillai", "Chennai", 13.09, 80.26, ["python", "pytorch", "computer vision"], 5, "Object detection system", True),
    ("Abhishek Jain", "Mumbai", 19.06, 72.88, ["c++", "linux", "networking"], 7, "Network security tool", False),
    ("Lakshmi Devi", "Hyderabad", 17.37, 78.50, ["python", "flask", "mongodb"], 2, "Expense tracker", True),
    ("Mohit Agarwal", "Pune", 18.51, 73.87, ["golang", "docker", "postgresql"], 4, "API gateway", True),
    ("Tanvi Deshmukh", "Ahmedabad", 23.03, 72.58, ["react", "typescript", "graphql"], 3, "Customer analytics", False),

    ("Suresh Naidu", "Vijayawada", 16.51, 80.65, ["java", "spring boot", "redis"], 5, "Ticket booking system", True),
    ("Nandini Roy", "Kolkata", 22.56, 88.37, ["python", "django", "celery"], 4, "Food delivery platform", True),
    ("Akash Mishra", "Delhi", 28.62, 77.20, ["javascript", "vue", "node"], 3, "Social networking app", False),
    ("Shreya Kapoor", "Gurugram", 28.45, 77.04, ["python", "tensorflow", "sql"], 6, "Customer churn prediction", True),
    ("Pranav Nair", "Kochi", 9.94, 76.28, ["flutter", "dart", "firebase"], 2, "Mobile banking app", True),
    ("Yash Thakur", "Nagpur", 21.15, 79.09, ["java", "kafka", "mongodb"], 5, "Order processing system", False),
    ("Keerthi Srinivas", "Chennai", 13.07, 80.28, ["python", "airflow", "spark"], 4, "Data pipeline platform", True),
    ("Ramesh Iyer", "Coimbatore", 11.01, 76.97, ["c", "embedded systems", "linux"], 7, "Industrial IoT controller", True),
    ("Simran Kaur", "Chandigarh", 30.73, 76.78, ["react", "node", "postgresql"], 3, "Event management app", False),
    ("Ankit Desai", "Surat", 21.17, 72.83, ["python", "fastapi", "docker"], 4, "Document processing API", True),

    ("Gaurav Saxena", "Bengaluru", 12.95, 77.58, ["java", "kafka", "elasticsearch"], 8, "Distributed search engine", True),
    ("Madhuri Rao", "Hyderabad", 17.39, 78.47, ["python", "opencv", "pytorch"], 5, "Retail shelf scanner", True),
    ("Irfan Khan", "Mumbai", 19.09, 72.86, ["php", "laravel", "redis"], 4, "Subscription management", False),
    ("Tanya Bose", "Kolkata", 22.57, 88.35, ["javascript", "angular", "java"], 6, "Enterprise CRM", True),
    ("Ravi Teja", "Visakhapatnam", 17.70, 83.21, ["python", "llm", "vector databases"], 3, "Knowledge search engine", True),
    ("Muskan Sharma", "Jaipur", 26.92, 75.80, ["python", "django", "postgresql"], 2, "Online examination system", False),
    ("Dinesh Patel", "Ahmedabad", 23.01, 72.56, ["go", "kubernetes", "aws"], 7, "Container orchestration tool", True),
    ("Aishwarya Menon", "Kochi", 9.92, 76.29, ["react", "typescript", "supabase"], 3, "Community marketplace", True),
    ("Rohit Kulkarni", "Pune", 18.54, 73.84, ["python", "scikit-learn", "pandas"], 4, "Credit risk analyzer", False),
    ("Sakshi Verma", "Noida", 28.53, 77.40, ["java", "spring cloud", "docker"], 5, "Cloud-based ERP", True),

    ("Naveen Kumar", "Chennai", 13.10, 80.24, ["python", "selenium", "pytest"], 3, "Automated testing framework", True),
    ("Riya Malhotra", "Delhi", 28.60, 77.23, ["react", "nextjs", "tailwind"], 2, "Portfolio builder", False),
    ("Ajay Reddy", "Hyderabad", 17.36, 78.51, ["python", "fastapi", "celery"], 4, "Payment reconciliation", True),
    ("Shalini Das", "Kolkata", 22.55, 88.36, ["java", "spring boot", "mysql"], 5, "Hospital management system", True),
    ("Pratik Shah", "Mumbai", 19.10, 72.89, ["python", "tensorflow", "keras"], 6, "Stock price prediction", False),
    ("Nisha Thomas", "Bengaluru", 12.94, 77.61, ["swift", "ios", "firebase"], 3, "Personal finance app", True),
    ("Vivek Anand", "Patna", 25.61, 85.14, ["javascript", "node", "mongodb"], 4, "Online marketplace", True),
    ("Anjali Nair", "Thiruvananthapuram", 8.52, 76.94, ["python", "flask", "postgresql"], 3, "Government service portal", False),
    ("Sanjay Rao", "Mysuru", 12.30, 76.64, ["c++", "opencv", "python"], 5, "Autonomous navigation system", True),
    ("Pallavi Joshi", "Nashik", 19.99, 73.79, ["react", "node", "mysql"], 2, "Real estate platform", True),

    ("Abhinav Gupta", "Gurugram", 28.47, 77.02, ["python", "spark", "kafka"], 7, "Real-time data processing", True),
    ("Tejaswini Rao", "Bengaluru", 12.99, 77.56, ["python", "langchain", "llm"], 3, "AI legal assistant", True),
    ("Farhan Ali", "Hyderabad", 17.41, 78.46, ["go", "grpc", "redis"], 5, "Real-time messaging server", False),
    ("Monica Fernandes", "Mumbai", 19.05, 72.90, ["react", "graphql", "node"], 4, "Travel management platform", True),
    ("Siddhi Patil", "Pune", 18.50, 73.88, ["python", "mlops", "mlflow"], 5, "ML deployment platform", True),
    ("Kishore Babu", "Vijayawada", 16.52, 80.64, ["java", "spring boot", "rabbitmq"], 4, "Warehouse management", False),
    ("Rashmi Sen", "Kolkata", 22.60, 88.35, ["python", "pandas", "power bi"], 3, "Business intelligence dashboard", True),
    ("Aman Choudhary", "Jaipur", 26.90, 75.78, ["php", "mysql", "javascript"], 5, "Hotel reservation system", True),
    ("Devika Krishnan", "Coimbatore", 11.03, 76.95, ["python", "iot", "mqtt"], 4, "Smart agriculture platform", False),
    ("Sahil Arora", "Chandigarh", 30.72, 76.77, ["java", "spring security", "jwt"], 3, "Identity management system", True),

    ("Karthik Subramanian", "Chennai", 13.05, 80.29, ["python", "aws", "terraform"], 6, "Cloud cost analyzer", True),
    ("Zoya Sheikh", "Mumbai", 19.11, 72.85, ["python", "llm", "rag"], 2, "AI customer support agent", True),
    ("Manish Yadav", "Delhi", 28.64, 77.19, ["c++", "algorithms", "linux"], 5, "High-performance search", False),
    ("Sreeja Nair", "Kochi", 9.95, 76.26, ["react", "node", "prisma"], 3, "Online grocery platform", True),
    ("Tarun Bhatia", "Noida", 28.55, 77.38, ["python", "docker", "kubernetes"], 4, "DevOps automation platform", True),
    ("Anusha Reddy", "Hyderabad", 17.35, 78.52, ["python", "pytorch", "transformers"], 5, "Document intelligence system", False),
    ("Rahul Chatterjee", "Kolkata", 22.54, 88.38, ["go", "postgresql", "redis"], 6, "Distributed task scheduler", True),
    ("Bhavana Shetty", "Mangaluru", 12.92, 74.85, ["flutter", "dart", "supabase"], 2, "Fitness tracking application", True),
    ("Chirag Mehta", "Ahmedabad", 23.04, 72.55, ["java", "microservices", "kafka"], 7, "Digital wallet platform", False),
    ("Harini Kumar", "Bengaluru", 12.93, 77.62, ["python", "computer vision", "opencv"], 4, "Traffic monitoring system", True),

    ("Vishal Pandey", "Lucknow", 26.84, 80.94, ["react", "nextjs", "firebase"], 3, "Online education portal", True),
    ("Deepa Srinivasan", "Chennai", 13.11, 80.23, ["java", "spring boot", "oracle"], 8, "Enterprise banking system", True),
    ("Akhil Varma", "Visakhapatnam", 17.68, 83.23, ["python", "fastapi", "mongodb"], 2, "Fleet tracking platform", False),
    ("Mitali Ghosh", "Kolkata", 22.57, 88.33, ["python", "nlp", "spacy"], 5, "Resume screening engine", True),
    ("Raghav Sethi", "Gurugram", 28.44, 77.05, ["go", "aws", "docker"], 6, "Serverless application platform", True),
    ("Pavithra Raj", "Coimbatore", 11.00, 76.98, ["python", "django", "celery"], 3, "Clinic booking application", False),
    ("Sameer Qureshi", "Mumbai", 19.04, 72.89, ["rust", "linux", "networking"], 7, "Network performance monitor", True),
    ("Janani Mohan", "Bengaluru", 12.98, 77.55, ["react", "typescript", "graphql"], 4, "Developer collaboration tool", True),
    ("Akanksha Jain", "Indore", 22.71, 75.87, ["python", "tensorflow", "pandas"], 3, "Demand forecasting system", False),
    ("Ritesh Kumar", "Patna", 25.60, 85.13, ["java", "hibernate", "postgresql"], 5, "Student management platform", True),

    ("Sanjana Gupta", "Delhi", 28.59, 77.22, ["python", "fastapi", "llm"], 4, "AI meeting summarizer", True),
    ("Gokul Krishnan", "Chennai", 13.04, 80.30, ["go", "kubernetes", "prometheus"], 6, "Infrastructure monitoring", True),
    ("Ayesha Khan", "Hyderabad", 17.42, 78.45, ["react", "node", "mongodb"], 3, "Food ordering application", False),
    ("Praveen Shetty", "Pune", 18.55, 73.83, ["python", "airflow", "snowflake"], 5, "Data warehouse automation", True),
    ("Shivani Kapoor", "Jaipur", 26.93, 75.77, ["java", "spring boot", "redis"], 4, "Inventory tracking system", True),
    ("Nitin Sahu", "Nagpur", 21.14, 79.10, ["python", "opencv", "yolo"], 3, "Industrial defect detection", False),
    ("Maya Thomas", "Thiruvananthapuram", 8.51, 76.95, ["javascript", "react", "supabase"], 2, "Community healthcare portal", True),
    ("Varsha Desai", "Surat", 21.18, 72.82, ["python", "django", "postgresql"], 4, "Invoice automation tool", True),
    ("Omkar Kulkarni", "Nashik", 20.00, 73.78, ["c++", "embedded systems", "iot"], 6, "Smart manufacturing controller", False),
    ("Srinivas Murthy", "Mysuru", 12.31, 76.63, ["python", "llm", "vector databases"], 5, "Enterprise knowledge assistant", True),
]


def init_db():
    Base.metadata.create_all(engine)
    with Session(engine) as s:
        if not s.scalar(select(Developer).limit(1)):
            keys = ["name", "city", "lat", "lng", "skills", "years", "product", "is_private"]
            s.add_all(Developer(**dict(zip(keys, row))) for row in SEED)
            s.commit()

def get_db():
    with Session(engine) as s:
        yield s
