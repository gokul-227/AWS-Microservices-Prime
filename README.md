# 🔢 Prime Generation Microservice (Docker-based AWS Lambda)

## 📌 Executive Summary (For Non-Technical Readers)
**What is this?**  
Imagine you need a specialized calculator that finds "prime numbers" (numbers like 2, 3, 5, 7 that can't be divided by anything else). This project is a digital version of that calculator.

**How does it work?**  
1. You send a request (e.g., "Find primes between 1 and 100").
2. The service quickly calculates the answer.
3. It remembers your request and the results in a digital "filing cabinet" (a database) so you can look at your history later.

**Why is it built this way?**  
- **Reliable (Docker)**: We package the software in a "container" so it works exactly the same way on any computer, whether it's the developer's laptop or a massive AWS server.
- **Cost-Effective (Serverless)**: It only runs when someone asks for a calculation. If no one is using it, it costs almost nothing.
- **Secure (VPC)**: We put the service inside a private digital vault (a Virtual Private Cloud) so it's protected from unauthorized internet access.

---

## 📂 Project Structure
Here is how the project files are organized:
```text
prime-microservice/
├── app/                  # 🧠 The Brain: Contains the actual logic and code
│   ├── main.py           # The "Front Desk": Handles incoming requests
│   ├── prime.py          # The "Calculator": The math logic for finding primes
│   ├── db.py             # The "Filing Clerk": Communicates with the database
│   ├── models.py         # The "Blueprint": Defines what the data looks like
│   └── requirements.txt  # The "Shopping List": External tools the code needs
├── docker/               # 📦 The Package: Instructions for building the container
│   └── Dockerfile        # The recipe for creating the "container" environment
├── terraform/            # 🏗️ The Construction Site: Instructions for building the AWS cloud
│   ├── vpc.tf            # Sets up the private network
│   ├── lambda.tf         # Sets up the serverless computer
│   └── ...               # Other cloud components (security, roles, etc.)
├── scripts/              # ⚡ The Shortcuts: Automation scripts for easy setup
│   └── deploy.sh         # One-click command to build and launch everything
├── DEPLOYMENT_REPORT.md  # ✅ The Receipt: Proof that everything is working
└── README.md             # 📖 The Manual: You are here!
```

---

## 🏗️ Technical Architecture

```mermaid
graph TD
    User([User / Client]) -->|1. Request| API_GW[AWS API Gateway]
    
    subgraph AWS Cloud Environment
        API_GW -->|2. Route| Lambda
        
        subgraph Virtual Private Cloud - VPC
            subgraph Private Subnet
                Lambda[AWS Lambda Function\nDocker Container Image]
            end
            NAT[NAT Gateway] -->|4. Internet Exit| Postgres
        end
        
        ECR[AWS ECR Repository] -.->|Pulls Image| Lambda
    end
    
    subgraph External Infrastructure
        Lambda -->|3. Save History| Postgres[(Render PostgreSQL Database)]
    end
```

---

## 🛠️ Tech Stack
- **Programming Language**: Python 3.11
- **Web Framework**: FastAPI (Modern, high-performance web framework)
- **Containerization**: Docker (Packaging for consistent environments)
- **Cloud Infrastructure**: AWS Lambda, VPC, ECR, API Gateway
- **Infrastructure as Code**: Terraform (Automated cloud setup)
- **Database**: PostgreSQL (hosted on Render.com)

---

## 📋 Prerequisites
1. **Docker Desktop**: To package the application.
2. **AWS CLI**: To communicate with your Amazon account.
3. **Terraform**: To build the cloud infrastructure.

---

## 🚀 How to Launch and Test

### 1. Launch everything
Run this single command to build the container and deploy it to the cloud:
```bash
./scripts/deploy.sh
```

### 2. Test the service
Once launched, you will get a URL. You can test it by clicking it or using these commands:

**Find Primes:**
```bash
# Replace <URL> with your result
curl -X GET "<URL>/primes?start=1&end=50"
```

**View History:**
```bash
curl -X GET "<URL>/history"
```

---

## 🧹 Cleanup (Stop Charges)
To remove all cloud resources and stop any costs:
```bash
cd terraform
terraform destroy -auto-approve
```

---

## 📊 Validation
For proof of deployment, detailed logs, and a list of all active cloud resources, see the **[Deployment Report](./DEPLOYMENT_REPORT.md)**.
