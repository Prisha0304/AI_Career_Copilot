
def demo_analysis(resume_text, user_goal):

    role = user_goal.lower().strip()

    # BACKEND DEVELOPER
    if "backend" in role:

        return {
            "mode": "Demo",
            "skills": [
                "Python",
                "SQL",
                "MySQL",
                "REST API",
                "Flask",
                "Database Management"
            ],

            "missing_skills": [
                "Django REST Framework",
                "Authentication and Authorization",
                "Docker",
                "Redis",
                "System Design"
            ],

            "roadmap": [
                "Learn Django REST Framework and build REST APIs.",
                "Understand JWT authentication and authorization.",
                "Learn Docker fundamentals and containerization.",
                "Practice Redis caching.",
                "Study basic system design concepts."
            ],

            "interview_questions": [
                "What is the difference between GET and POST?",
                "Explain REST API architecture.",
                "What is database normalization?",
                "What is the difference between SQL and NoSQL?",
                "Explain authentication and authorization."
            ]
        }

    # FRONTEND DEVELOPER
    elif "frontend" in role:

        return {
            "mode": "Demo",
            "skills": [
                "HTML",
                "CSS",
                "JavaScript",
                "React.js",
                "Next.js",
                "Responsive Web Design"
            ],

            "missing_skills": [
                "TypeScript",
                "Advanced React Hooks",
                "State Management",
                "Frontend Testing",
                "Web Performance Optimization"
            ],

            "roadmap": [
                "Learn TypeScript fundamentals.",
                "Practice advanced React Hooks.",
                "Learn Zustand or Redux for state management.",
                "Explore Jest and React Testing Library.",
                "Optimize frontend performance."
            ],

            "interview_questions": [
                "What is the Virtual DOM?",
                "Explain useState and useEffect.",
                "What is the difference between props and state?",
                "What is event bubbling?",
                "Explain server-side rendering."
            ]
        }

    # PYTHON DEVELOPER
    elif "python" in role:

        return {
            "mode": "Demo",
            "skills": [
                "Python",
                "Object-Oriented Programming",
                "SQL",
                "Flask",
                "REST API",
                "Database Management"
            ],

            "missing_skills": [
                "Advanced Python",
                "Django",
                "Pytest",
                "Async Programming",
                "Docker"
            ],

            "roadmap": [
                "Practice Python decorators and generators.",
                "Build applications using Django.",
                "Learn unit testing using Pytest.",
                "Understand asynchronous programming.",
                "Containerize a Python application using Docker."
            ],

            "interview_questions": [
                "What are Python decorators?",
                "Explain list and tuple differences.",
                "What is a Python generator?",
                "What is exception handling?",
                "Explain Python memory management."
            ]
        }

    # DATA ANALYST
    elif "data analyst" in role or "data analytics" in role:

        return {
            "mode": "Demo",
            "skills": [
                "Python",
                "SQL",
                "Pandas",
                "Data Cleaning",
                "Data Analysis"
            ],

            "missing_skills": [
                "Advanced Excel",
                "Power BI",
                "Tableau",
                "Statistics",
                "Data Visualization"
            ],

            "roadmap": [
                "Learn advanced Excel.",
                "Create dashboards using Power BI.",
                "Practice Tableau visualizations.",
                "Study descriptive and inferential statistics.",
                "Build an end-to-end data analytics project."
            ],

            "interview_questions": [
                "What is data cleaning?",
                "Explain SQL joins.",
                "What is the difference between WHERE and HAVING?",
                "What is the Pandas library?",
                "Explain the difference between mean and median."
            ]
        }

    # FULL STACK DEVELOPER
    elif "full stack" in role or "fullstack" in role:

        return {
            "mode": "Demo",
            "skills": [
                "HTML",
                "CSS",
                "JavaScript",
                "React.js",
                "Node.js",
                "Express.js",
                "MongoDB",
                "REST API"
            ],

            "missing_skills": [
                "TypeScript",
                "Authentication",
                "Testing",
                "Docker",
                "Deployment and CI/CD"
            ],

            "roadmap": [
                "Learn TypeScript.",
                "Implement JWT authentication.",
                "Practice frontend and backend testing.",
                "Learn Docker.",
                "Deploy a full-stack application with CI/CD."
            ],

            "interview_questions": [
                "Explain the MERN stack.",
                "What is middleware in Express.js?",
                "What is MongoDB aggregation?",
                "Explain React component lifecycle.",
                "How does frontend communicate with backend?"
            ]
        }

    # DEVOPS ENGINEER
    elif "devops" in role or "cloud engineer" in role:

        return {
            "mode": "Demo",
            "skills": [
                "Python",
                "Linux Basics",
                "Git",
                "GitHub",
                "Basic Networking"
            ],

            "missing_skills": [
                "Docker",
                "Kubernetes",
                "Jenkins",
                "AWS",
                "CI/CD",
                "Terraform"
            ],

            "roadmap": [
                "Learn Docker and containerization.",
                "Understand Kubernetes fundamentals.",
                "Build CI/CD pipelines using Jenkins.",
                "Learn AWS cloud services.",
                "Practice Infrastructure as Code using Terraform."
            ],

            "interview_questions": [
                "What is DevOps?",
                "Explain CI/CD.",
                "What is Docker?",
                "What is Kubernetes?",
                "What is the difference between continuous delivery and deployment?"
            ]
        }

    # GENERAL SOFTWARE DEVELOPER
    else:

        return {
            "mode": "Demo",
            "skills": [
                "Python",
                "SQL",
                "JavaScript",
                "HTML",
                "CSS",
                "Git and GitHub"
            ],

            "missing_skills": [
                "Data Structures and Algorithms",
                "REST API",
                "Testing",
                "Cloud Fundamentals",
                "System Design"
            ],

            "roadmap": [
                "Practice arrays, strings and basic algorithms.",
                "Learn REST API development.",
                "Understand software testing.",
                "Explore cloud computing fundamentals.",
                "Study basic system design."
            ],

            "interview_questions": [
                "Explain object-oriented programming.",
                "What are data structures?",
                "What is an API?",
                "Explain the software development life cycle.",
                "What is the difference between SQL and NoSQL?"
            ]
        }
