# 🛒 Product Scraper

A Python project to scrape product details (title, price, ratings, reviews) from **Amazon** and save the data into a **CSV file**.  

This project uses **BeautifulSoup4**, **Requests**, and **lxml** for web scraping.


## ✨ Features

- 🏷️ Scrapes **product title**, **price**, **stars**, and **customer rating**  

- 🌐 Supports **multiple product URLs**  

- 💾 Saves data to a **well-structured CSV file**  

- 🛠️ Includes **logging** for easier debugging  

- ⏳ Adds **random delays** to reduce scraping blocks 


## 🛠️ Prerequisites

- 🐍 Python **3.10+** installed  
- 📦 **Virtual environment** (`venv`) recommended 


## 1️⃣ Step 1: Clone the Project

```
git clone <your-repo-url>
cd <project-folder>
```


## 2️⃣ Step 2: Set Up Virtual Environment

1. Create a virtual environment:

```
python3 -m venv ws_env

```


2. Activate the virtual environment:

- Mac/Linux:

```
source ws_env/bin/activate

```

- Windows (CMD):

```
ws_env\Scripts\activate

```


- Windows (PowerShell):

```
.\ws_env\Scripts\activate

```


## 3️⃣ Step 3: Install Dependencies

```

pip install requests beautifulsoup4 lxml

```

## 4️⃣ Step 4: Configure Product URLs

Open amazon_scraper.py and edit the urls list to include the Amazon product URLs you want to scrape:


```

urls = [
    "https://www.amazon.in/Apple-Headphones-Cancellation-Transparency-Personalised/dp/B0DGJ7S59D/",
    "https://www.amazon.in/Another-Product-URL/"
]


```


## 5️⃣ Step 5: Run the Scraper

```

python filename.py

```

The script will scrape each URL in the list

Adds a random delay between requests to reduce the risk of blocking

Outputs logs to the terminal


## 6️⃣ Step 6: Check the Output

After running, a CSV file amazon_data.csv will be created in the project folder.

Columns include: Title, Price, Stars, Rating, URL


## 7️⃣ Step 7: Notes for Testing

- ✅ Make sure the virtual environment is activated before running

- ✅ Ensure dependencies are installed

- ✅ Check that the URLs in the list are correct and publicly accessible

- ✅ For testing, a single product URL is sufficient

- ⚠️ If scraping fails, logs in the terminal will show the error


## 👨‍💻 Author

- Developed by: sai chaitanya koduri

- Email: k.saichaitanya222@gmail.com