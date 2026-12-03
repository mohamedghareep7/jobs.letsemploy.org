# Jobs Scraper

A Python script that scrapes job listings from jobs.letsemploy.org and saves them into a CSV file.

## What it does

- Opens the jobs website using Selenium and Chrome
- Scrolls down 3 times to load more jobs
- Extracts the data of each job card
- Saves everything into a CSV file

## Data collected

- Job title
- Company name
- Location
- Job type (permanent, percentage, remote)
- Salary (or "no selery found" if missing)
- Posting time
- Description
- Job link

## Requirements

- Python 3
- Google Chrome
- Selenium

## Output

The results are saved in a file named all jop.csv in the same folder as the script.

## Notes

- The page is scrolled using document.body.scrollHeight, so it reaches the bottom whatever the page length
- The number of scrolls can be changed by repeating the scroll lines or using a for loop

## Author

Mohamed, Alexandria, Egypt
