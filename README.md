# Healthcare Data Insights (HDI)

## Project Description

Healthcare Data Insights (HDI) is a web-based healthcare analytics application designed to make healthcare data easier to understand through interactive visualizations, statistical summaries, and automated insights.

The application uses a synthetic healthcare dataset to help users explore information, identify trends, and understand healthcare statistics without needing advanced data analysis experience.

## Problem Being Solved

Healthcare datasets can contain large amounts of information that are difficult to interpret. Healthcare Data Insights makes this information more accessible by organizing data and presenting it through understandable charts, statistics, and summaries.

## Target Users

- Healthcare students
- Biology students
- Researchers
- Healthcare educators
- Individuals interested in healthcare data analysis

## Project Status

**Current status: Final MVP completed, enhanced, tested, and deployed.**

### Completed Features

- Flask backend and API endpoints.
- Synthetic healthcare dataset.
- Interactive healthcare analytics dashboard.
- Five summary statistics:
  - Total visits
  - Emergency visits
  - Average wait time
  - Readmission rate
  - Patient satisfaction
- Interactive charts showing monthly healthcare trends.
- Monthly data explorer that allows users to select and view individual months.
- Automated statistical insights identifying important data trends.
- Five passing automated tests using pytest.
- Docker image build and container testing.
- GitHub feature branches and pull request workflow.
- GitHub Actions automated testing workflow.
- Google Cloud Run deployment.
- Jira project planning and task tracking.
- Confluence project documentation.

## Current Statistical Insights

The application calculates insights from the healthcare dataset, including:

- Highest readmission rate: March (8.5%).
- Highest patient satisfaction: September (91).
- Longest average wait time: March (38 minutes).

These insights are calculated from the dataset using application logic. The application does not currently use an AI model to generate explanations.

## Google Cloud Deployment

The application is deployed using Google Cloud Run.

**Live application:**  
https://healthcare-data-insights-1004967018283.us-central1.run.app

### Deployment Process

1. Built the Docker image using Google Cloud Build.
2. Stored the image in Google Artifact Registry.
3. Deployed the container to Google Cloud Run in the `us-central1` region.
4. Verified the deployment using the application's API endpoints.

## API Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Application homepage |
| `/api/summary` | Returns overall healthcare statistics |
| `/api/trends` | Returns monthly healthcare trends |
| `/api/monthly?month=January` | Returns data for a selected month |
| `/api/insights` | Returns automatically calculated statistical insights |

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
| GitHub Actions | Automated testing workflow |
| Google Cloud Build | Container image building |
| Google Artifact Registry | Container image storage |
| Google Cloud Run | Cloud deployment |
| GitHub | Version control and collaboration |
| Jira | Agile task management |
| Confluence | Project documentation |
| GitHub Copilot | AI-assisted development |
| ChatGPT | AI-assisted planning, debugging, and documentation |

## Testing and Continuous Integration

The application includes automated tests using pytest.

The test suite contains five tests covering:

- Homepage functionality.
- Summary API response.
- Trends API response.
- Dashboard content.
- Monthly trends data structure and values.

Tests are run locally using:

```bash
python -m pytest -v
```

A GitHub Actions workflow automatically runs the test suite when changes are pushed to the `main` branch or when a pull request targets `main`.

The GitHub Actions workflow was successfully executed, confirming that automated testing is working.

## Agile Development

The project was developed using an Agile approach. Work was organized into tasks and tracked through Jira. Development used feature branches and pull requests to manage changes before merging them into the main branch.

Project planning, development progress, and documentation were maintained in Confluence.

### Sprint 1 – MVP Construction (Unit 12)

- Created the initial Flask application.
- Developed the synthetic healthcare dataset.
- Built the initial dashboard.
- Created API endpoints.
- Added initial automated tests.
- Configured Docker and deployed the application.

### Sprint 2 – CI/CD (Unit 13)

- Worked on automated testing and deployment processes.
- Used GitHub for version control.
- Configured GitHub Actions to automatically run tests.
- Documented development progress and project updates.

### Sprint 3 – Feature Implementation (Unit 14)

- Added the monthly data explorer.
- Implemented automated statistical insights.
- Improved dashboard styling and functionality.
- Added and verified automated tests.
- Updated project documentation.
- Rebuilt and redeployed the application to Google Cloud Run.
- Verified the live application and API endpoints.

## AI-Assisted Development

AI tools supported parts of the development process, including application planning, architecture discussions, debugging, troubleshooting, and documentation.

ChatGPT was used as a support tool for reviewing implementation decisions and resolving development issues. GitHub Copilot was also available for AI-assisted coding.

AI-generated suggestions were reviewed and tested before being included in the project. The current application uses calculated statistical insights rather than an integrated AI model.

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

### 1. Clone the Repository

```bash
git clone https://github.com/kernda3-hash/healthcare-data-insights.git
cd healthcare-data-insights
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the Application

```bash
python app.py
```

Open the local application in your browser at:

```text
http://127.0.0.1:5000
```

### 6. Run Automated Tests

```bash
python -m pytest -v
```

## Project Links

- **GitHub Repository:** https://github.com/kernda3-hash/healthcare-data-insights
- **Live Application:** https://healthcare-data-insights-1004967018283.us-central1.run.app
- **Jira Project:** https://newberry-team-pc1itam1.atlassian.net/jira/software/projects/HDI/boards/3/backlog
- **Confluence Documentation:** https://newberry-team-pc1itam1.atlassian.net/wiki/external/M2NjOTU3NjBlY2VhNDVjOWI5YjY4YzlmNGYzODM4ZWM

## Limitations and Future Improvements

- The application uses synthetic healthcare data rather than real patient records.
- Statistical insights are calculated automatically and are not AI-generated explanations.
- Future improvements could include more advanced filtering, additional statistical explanations, and integration with an AI model.

## Conclusion

Healthcare Data Insights provides an accessible way to explore healthcare data through interactive visualizations, statistical summaries, and automated insights. The project demonstrates the use of Python, Flask, data analysis, automated testing, Docker, cloud deployment, GitHub Actions, and Agile development practices.
