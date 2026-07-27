📊 CodeAlpha Data Analytics Internship

This repository contains the tasks completed as part of the CodeAlpha Data Analytics Internship. The project demonstrates practical skills in Web Scraping, Exploratory Data Analysis (EDA), and Data Visualization using Python.

---

Project Overview

The project uses the Books to Scrape website as the data source. Book information was collected through web scraping, analyzed using Pandas, and visualized using Matplotlib to extract meaningful insights.

---

Technologies Used

- Python 3
- Jupyter Notebook
- Requests
- BeautifulSoup4
- Pandas
- Matplotlib

---

Project Structure

```
CodeAlpha_Project/
│
├── CodeAlpha_Task1_Web_Scraping.ipynb
├── CodeAlpha_Task2_EDA.ipynb
├── CodeAlpha_Task3_Data_Visualization.ipynb
│
├── books_1000.csv
├── books_1000_cleaned.csv
│
├── README.md
└── requirements.txt
```



Task 1 – Web Scraping

Objective

Scrape book details from the Books to Scrape website using Python.

Libraries Used

- Requests
- BeautifulSoup
- Pandas

Extracted Information

- Book Title
- Price
- Availability
- Rating

Output

- books_1000.csv



Task 2 – Exploratory Data Analysis (EDA)

Objective

Analyze and clean the scraped dataset to understand its structure and extract useful insights.

Analysis Performed

- Displayed dataset information
- Checked dataset shape
- Viewed column names
- Generated descriptive statistics
- Checked missing values
- Cleaned the Price column
- Calculated:
  - Average Price
  - Median Price
  - Minimum Price
  - Maximum Price
  - Standard Deviation
- Analyzed Rating distribution
- Analyzed Availability
- Identified the most expensive and cheapest books

Output

- books_1000_cleaned.csv



Task 3 – Data Visualization

Objective

Visualize the cleaned dataset using different types of charts.

Charts Created

- Rating Distribution (Bar Chart)
- Price Distribution (Histogram)
- Availability (Pie Chart)
- Price Distribution (Box Plot)
- Average Price by Rating (Bar Chart)



Dataset Source

Books to Scrape

https://books.toscrape.com/

---

How to Run the Project

1. Clone the repository

```bash
git clone https://github.com/SwatiJani07/CodeAlpha_Project.git
```

2. Install the required libraries

```bash
pip install -r requirements.txt
```

3. Launch Jupyter Notebook

```bash
jupyter notebook
```

4. Open and run the notebooks in order

- CodeAlpha_Task1_Web_Scraping.ipynb
- CodeAlpha_Task2_EDA.ipynb
- CodeAlpha_Task3_Data_Visualization.ipynb

---

Outputs

- books_1000.csv
- books_1000_cleaned.csv
- Visualizations created using Matplotlib

---

Author

Swati_Jani

CodeAlpha Data Analytics Intern

GitHub:
https://github.com/SwatiJani07

---

Acknowledgement

This project was completed as part of the CodeAlpha Data Analytics Internship. It demonstrates practical implementation of web scraping, data preprocessing, exploratory data analysis, and data visualization using Python.
