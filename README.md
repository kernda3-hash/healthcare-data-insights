# Healthcare Data Insights (HDI)

## Project Description

Healthcare Data Insights (HDI) is a web-based application designed to make healthcare data easier to understand through interactive visualizations, statistical analysis, and future AI-generated explanations.

The application uses synthetic healthcare datasets to help users explore information, identify trends, and understand statistical findings without needing advanced data analysis experience.

## Problem Being Solved

Healthcare datasets can contain large amounts of information that are difficult to interpret. Healthcare Data Insights makes this information more accessible by organizing data and presenting it through understandable charts, statistics, and summaries.

## Target Users

- Healthcare students
- Biology students
- Researchers
- Healthcare educators
- Individuals interested in healthcare data analysis

## Current Features

The current minimum viable product (MVP) includes:

- A healthcare analytics dashboard.
- Five summary statistics:
  - Total visits
  - Emergency visits
  - Average wait time
  - Readmission rate
  - Patient satisfaction
- Interactive charts showing monthly healthcare trends.
- A Flask backend with API endpoints.
- Synthetic sample healthcare data.
- Automated tests using pytest.
- Docker configuration for running the application in a container.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Backend web framework |
| Pandas | Data processing and analysis |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Dashboard functionality |
| Chart.js | Interactive charts |
| pytest | Automated testing |
| Docker | Containerization |
| Google Cloud Run | Planned cloud deployment |

## Project Structure

```text
healthcare-data-insights/
|
|-- app/
|   |-- data/
|   |   |-- healthcare_data.csv
|   |
|   |-- static/
|   |   |-- css/
|   |   |   |-- style.css
|   |   |
|   |   |-- js/
|   |       |-- dashboard.js
|   |
|   |-- templates/
|       |-- index.html
|
|-- tests/
|   |-- test_app.py
|
|-- app.py
|-- Dockerfile
|-- .dockerignore
|-- requirements.txt
|-- README.md
```

## Running the Application Locally

### Requirements

- Python 3.12 or newer
- pip

### 1. Clone the repository

```bash
git clone https://github.com/kernda3-hash/healthcare-data-insights.git
cd healthcare-data-insights
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Start the application

```bash
python app.py
```

Open the following address in your browser:

`http://127.0.0.1:5000`

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Displays the healthcare dashboard |
| `/api/summary` | Returns calculated healthcare summary statistics |
| `/api/trends` | Returns monthly healthcare data for the charts |

## Automated Testing

The project uses pytest to test the Flask application and its API endpoints.

Run the tests with:

```bash
python -m pytest -v
```

The current test suite contains four tests covering:

- Homepage loading
- Summary API response
- Trends API response
- Dashboard content

**Current test result: 4 tests passed.**

## Running with Docker

Docker can be used to build and run the application in a container.

### 1. Build the Docker image

```bash
docker build -t healthcare-data-insights .
```

### 2. Run the container

```bash
docker run --rm -d -p 8080:8080 --name hdi-dashboard healthcare-data-insights
```

### 3. Open the application

`http://localhost:8080`

### 4. Stop the container

```bash
docker stop hdi-dashboard
```

The Docker image and running container have been tested locally. The dashboard and summary API both worked successfully through the container.

## Data Privacy and Limitations

This project uses synthetic sample healthcare data created for educational and demonstration purposes. It does not use real patient records or identifiable health information.

The dashboard is an educational analytics tool. Its statistics should not be treated as medical advice or used to make decisions about individual patients.

## AI Tools and Development

AI tools have supported parts of the project development process, including planning, application architecture, debugging, and documentation.

# Healthcare Data Insights (HDI)

## Project Description

Healthcare Data Insights (HDI) is a web-based application designed to make healthcare data easier to understand through interactive visualizations, statistical analysis, and future AI-generated explanations.

The application uses synthetic healthcare datasets to help users explore information, identify trends, and understand statistical findings without needing advanced data analysis experience.

## Problem Being Solved

Healthcare datasets can contain large amounts of information that are difficult to interpret. Healthcare Data Insights makes this information more accessible by organizing data and presenting it through understandable charts, statistics, and summaries.

## Target Users

- Healthcare students
- Biology students
- Researchers
- Healthcare educators
- Individuals interested in healthcare data analysis

## Current Features

The current minimum viable product (MVP) includes:

- A healthcare analytics dashboard.
- Five summary statistics:
  - Total visits
  - Emergency visits
  - Average wait time
  - Readmission rate
  - Patient satisfaction
- Interactive charts showing monthly healthcare trends.
- A Flask backend with API endpoints.
- Synthetic sample healthcare data.
- Automated tests using pytest.
- Docker configuration for running the application in a container.
- Deployment through Google Cloud Run.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Backend web framework |
| Pandas | Data processing and analysis |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Dashboard functionality |
| Chart.js | Interactive charts |
| pytest | Automated testing |
| Docker | Containerization |
| Google Cloud Build | Container image building |
| Google Artifact Registry | Container image storage |
| Google Cloud Run | Cloud deployment |
| GitHub | Version control and collaboration |
| Jira | Agile task management |
| Confluence | Project documentation |
| GitHub Copilot | AI-assisted coding and testing |
| ChatGPT | AI-assisted planning, debugging, and documentation |

## Project Structure

```text
healthcare-data-insights/
|
|-- app/
|   |-- data/
|   |   |-- healthcare_data.csv
|   |
|   |-- static/
|   |   |-- css/
|   |   |   |-- style.css
|   |   |
|   |   |-- js/
|   |       |-- dashboard.js
|   |
|   |-- templates/
|       |-- index.html
|
|-- tests/
|   |-- test_app.py
|
|-- app.py
|-- Dockerfile
|-- .dockerignore
|-- requirements.txt
|-- README.md
```

## Running the Application Locally

### Requirements

- Python 3.12 or newer
- pip

### 1. Clone the repository

```bash
git clone https://github.com/kernda3-hash/healthcare-data-insights.git
cd healthcare-data-insights
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Start the application

```bash
python