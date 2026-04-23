# ASDQ Web Application

When I searched for Autism Symptoms Dimensions Questionnaire online quiz, I could not find anything. It was inaccessible and making the chart seemed difficult. So I made one for yall. A simple web-based implementation of the ASDQ questionnaire that collects responses, computes category-wise scores, and visualizes results using a radar chart.

## ASDQ



## Live Demo

## Features

- 39-question Likert-scale questionnaire
- Category-wise scoring
- Reverse scoring handled at input level
- Automatic calculation of:
    Category averages
    Total ASDQ score
    Index scores (SCI, RRB)
- Radar chart visualization (Matplotlib)
- Clean, minimal UI with pastel theme

## How it works

1. User completes the questionnaire
2. Responses are submitted to a Flask Backend
3. Backend: Maps responses to categories, computes average, Generates a radar chart image
4. Results are displayed on the same page

## Tech Stack
- Frontend: HTML
- Backend: Python (Flask)
- Visualization: Matplotlib
- Deployment: Render

## Project Structure
```text
project/
│
├── app.py
├── requirements.txt
├── static/ # generated charts
└── templates/ # HTML files
```
## To Run locally

``` bash
git clone https://github.com/spidersenses/asdq_site.git
cd asdq_site

pip install -r requirements.txt
python app.py
```

Then open:

http://127.0.0.1:5000/

## Notes

- Charts are generated dynamically and saved in /static
- On deployment (Render free tier), files may not persist between restarts
- This tool is intended for research/educational use

## Future Improvements

- Persistent storage of results
- Downloadable report PDF
- Collecting data as sample for research to test the reliability of the metrics
- Better, descriptive and inclusively worded questionnaire

## Author

spidersenses
