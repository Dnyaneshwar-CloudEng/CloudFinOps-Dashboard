# CloudFinOps – AWS Cloud Cost Monitoring & Optimization Dashboard

![AWS](https://img.shields.io/badge/Cloud-AWS-orange?logo=amazonaws)
![Python](https://img.shields.io/badge/Language-Python-blue?logo=python)
![MySQL](https://img.shields.io/badge/Database-MySQL-blue?logo=mysql)
![Grafana](https://img.shields.io/badge/Monitoring-Grafana-orange?logo=grafana)
![Boto3](https://img.shields.io/badge/AWS_SDK-Boto3-yellow)
![Status](https://img.shields.io/badge/Project-Completed-success)

## 📌 Project Overview

**CloudFinOps** is an AWS Cloud Cost Monitoring and Optimization Dashboard developed to collect, store, analyze, and visualize AWS cloud spending.

The project uses **AWS Cost Explorer API, Python (Boto3), MySQL, and Grafana** to automate AWS cost data collection and provide visual insights into cloud expenses.

The dashboard helps monitor daily AWS costs, analyze service-wise expenses, and understand cloud spending trends.

## 🎯 Project Objectives

- Automate AWS cost data collection using Python and Boto3.
- Retrieve AWS billing information through AWS Cost Explorer.
- Store AWS cost records in a MySQL database.
- Integrate MySQL with Grafana for cost visualization.
- Monitor daily AWS spending and service-wise costs.
- Support better cloud cost visibility and FinOps practices.

## 🏗️ Architecture

```text
             AWS Cloud
                 |
                 ▼
          AWS Cost Explorer
                 |
                 ▼
          Python + Boto3
                 |
                 ▼
          Cost Data Collection
                 |
                 ▼
             MySQL DB
             (finops_db)
                 |
                 ▼
              Grafana
                 |
                 ▼
       CloudFinOps Dashboard
                 |
       ┌─────────┼──────────┐
       ▼         ▼          ▼
    Daily     Service-wise  Total
    Cost      Cost Analysis Cost
    Trend                   Summary
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Amazon Web Services (AWS) | Cloud platform |
| AWS Cost Explorer | Retrieve AWS cost information |
| AWS IAM | Secure AWS access and permissions |
| Python | Automation and data collection |
| Boto3 | AWS SDK for Python |
| MySQL | Store AWS cost records |
| Grafana | Dashboard and visualization |
| AWS CLI | AWS account configuration |
| Git & GitHub | Version control and project hosting |

## ✨ Key Features

### 1. AWS Cost Data Collection
- Connects to AWS using Boto3.
- Retrieves daily cost information through AWS Cost Explorer.
- Groups cost data by AWS service.
- Supports automated cost data collection.

### 2. MySQL Database Integration
- Creates and manages the `finops_db` database.
- Stores AWS cost information in MySQL.
- Uses Python MySQL Connector for database connectivity.
- Supports cost record insertion and updates.

### 3. Grafana Dashboard

The project includes three main dashboard visualizations:

**Daily AWS Cost Trend**
- Visualizes daily AWS cost changes.
- Helps understand spending trends over time.

**AWS Service-wise Cost Analysis**
- Displays cost information grouped by AWS services.
- Helps identify services contributing to cloud expenses.

**Total AWS Cost**
- Displays aggregated AWS cost information.
- Supports INR currency display in Grafana.

## 📊 Project Implementation – 7 Phases

| Phase | Implementation | Status |
|---|---|---|
| 1 | Project Setup and Environment Configuration | ✅ Completed |
| 2 | AWS CLI and AWS Configuration | ✅ Completed |
| 3 | Python and Boto3 Integration | ✅ Completed |
| 4 | AWS Cost Explorer Data Collection | ✅ Completed |
| 5 | MySQL Database Integration | ✅ Completed |
| 6 | AWS Cost Data Storage in MySQL | ✅ Completed |
| 7 | Grafana Dashboard Integration | ✅ Completed |

## 📁 Project Structure

```text
CloudFinOps/
│
├── database/
│   ├── __init__.py
│   └── db_connection.py
│
├── scripts/
│   ├── collect_costs.py
│   ├── fetch_aws_cost.py
│   ├── save_costs_to_mysql.py
│   └── test_db_connection.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

Install the following:

- Python 3.x
- AWS CLI
- MySQL Server
- MySQL Workbench
- Grafana
- Git
- Visual Studio Code

### Step 1: Clone the Repository

```bash
git clone https://github.com/Dnyaneshwar-CloudEng/CloudFinOps.git

cd CloudFinOps
```

### Step 2: Create a Python Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure AWS CLI

Configure your AWS CLI credentials:

```bash
aws configure --profile cloudfinops
```

Configure the AWS region:

```text
Region: us-east-1
Output format: json
```

Ensure your IAM identity has the required Cost Explorer read permissions.

### Step 5: Configure MySQL Database

Create the database:

```sql
CREATE DATABASE finops_db;
```

Configure your `.env` file:

```env
DB_HOST=127.0.0.1
DB_PORT=3307
DB_USER=finops_app
DB_PASSWORD=your_mysql_password
DB_NAME=finops_db
```

**Security Note:** Never upload `.env` or AWS credentials to GitHub. Keep sensitive files in `.gitignore`.

### Step 6: Test Database Connection

```bash
python -m scripts.test_db_connection
```

### Step 7: Collect AWS Cost Data

```bash
python -m scripts.fetch_aws_cost
```

### Step 8: Save AWS Cost Data into MySQL

```bash
python -m scripts.save_costs_to_mysql
```

### Step 9: Configure Grafana

1. Open Grafana at `http://localhost:3000`.
2. Navigate to Connections → Data Sources.
3. Add MySQL as a data source.
4. Configure the MySQL connection:

| Setting | Value |
|---|---|
| Host | `127.0.0.1:3307` |
| Database | `finops_db` |
| Username | `finops_app` |
| Password | Your MySQL application password |

5. Click **Save & test**.
6. Create a new dashboard.
7. Configure SQL queries to visualize AWS cost data.

## 📈 Dashboard Features

The Grafana dashboard provides:

- Daily AWS cost monitoring.
- AWS service-wise cost analysis.
- Aggregated AWS cost summary.
- INR currency display.

## 🔐 Security Considerations

- AWS access is configured using IAM credentials.
- Database credentials are stored in environment variables.
- `.env` is excluded from Git tracking.
- Avoid exposing AWS access keys, passwords, and account credentials in public repositories.

## 🚀 Future Enhancements

- AWS cost threshold alerts using Amazon SNS.
- Automated notifications for unexpected cost increases.
- Historical cost comparison.
- Advanced cloud cost optimization recommendations.
- Docker-based deployment.
- Jenkins CI/CD pipeline integration.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- AWS Cost Explorer and IAM.
- AWS SDK for Python (Boto3).
- Python-based cloud automation.
- MySQL database integration.
- Grafana dashboard configuration.
- Cloud cost monitoring and FinOps concepts.
- AWS infrastructure and cloud operations.
  
## 📸 Project Screenshots

### 1. Grafana Dashboard
![Grafana Dashboard](screenshots/grafana-dashboard.png)

### 2. AWS Cost Explorer
![AWS Cost Explorer](screenshots/aws-cost-explorer.png)

### 3. MySQL Database
![MySQL Database](screenshots/mysql-database.png)

### 4. Automated Cost Data Collection
![Cost Data Collection](screenshots/cost-data-collection.png)

## 👨‍💻 Author

**Dnyaneshwar Nangrale**

MCA – Cloud Computing  
MIT ADT University, Pune, Maharashtra

**Areas of Interest:** AWS Cloud Computing | DevOps | Cloud Infrastructure | FinOps

## 🔗 Project Repository

[CloudFinOps – GitHub Repository](https://github.com/Dnyaneshwar-CloudEng/CloudFinOps)

---

⭐ If you find this project useful, consider giving the repository a star!

**CloudFinOps – Monitor Cloud Spending. Understand Costs. Optimize Cloud Resources.**
