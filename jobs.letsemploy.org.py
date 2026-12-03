# import requests
# from bs4 import BeautifulSoup
# import csv

# url = "https://jobs.letsemploy.org/"
# response = requests.get(url)
# # print(response)
# # print(response.text[:1000])

# soup = BeautifulSoup(response.text , "html.parser")

# container = soup.find_all("div" , class_="col-12 col-xl-6")
# # print(container)

# for jop in container:
#     jop_titel = jop.find("h3" , class_="card-title mb-2").text.strip()
#     print("jop titel :" , jop_titel)


# =========================================================
# selenium
# =========================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
import csv
import time

all_jops = []

driver = webdriver.Chrome()
driver.get("https://jobs.letsemploy.org/")

# driver.execute_script("window.scrollTo(0, document.body.scrollHeight)") # document.body.scrollHeight = 30000 بينزل لآخر الصفحة مهما كان طولها، بدل ما أكتب رقم تخمين زي
driver.execute_script("window.scrollTo(0, 30000)")  # execute_script = تنفيذ كود جافي اسكريبت
                                                    # window.scrollTo(0, 30000) =  تحريك الصفحه من صفر الي ثلاتون الف بكسل كتخمين
time.sleep(3)
driver.execute_script("window.scrollTo(0, 30000)")
time.sleep(3)
driver.execute_script("window.scrollTo(0, 30000)")
time.sleep(3)

container = driver.find_elements(By.XPATH , '//div[@class="col-12 col-xl-6"]')
# print(container)

for jop in container :
    jop_title = jop.find_element(By.XPATH , './/h3[@class="card-title mb-2"]').text
    print("jop titel :" , jop_title)

    Company_Name = jop.find_element(By.XPATH , './/a[@class="text-reset"]').text
    print("Company Name :" , Company_Name)

    location = jop.find_element(By.XPATH , './/div[@class="text-secondary small mt-1"]').text
    print("location :" , location)

    Permanent = ""
    percentage = ""
    remote = ""
    try:
        Permanent = jop.find_element(By.XPATH , './/span[@class="badge bg-purple-lt"]').text
    except:
        pass
    try:
        percentage = jop.find_element(By.XPATH , './/span[@class="badge bg-blue-lt"]').text
    except:
        pass
    try:
        remote = jop.find_element(By.XPATH , './/span[@class="badge bg-green-lt"]').text
    except:
        pass

    jop_type = Permanent + " " + percentage + " " + remote
    print("jop type :" , jop_type)

    try:
        selery = jop.find_element(By.XPATH , './/div[@class="fw-bold d-flex flex-wrap align-items-center gap-1"]').text.replace("\n", " ").strip()
        print("selery :" , selery)
    except:
        selery = "no selery found"
        print("selery :" , selery)

    datetime = jop.find_element(By.XPATH , './/time[@class="d-inline-flex align-items-center gap-1"]').text
    print("time :" , datetime)

    Description = jop.find_element(By.XPATH , './/p[@class="job-teaser text-secondary small mb-3"]').text
    print("Description :" , Description)

    jop_link = jop.find_element(By.XPATH , './/h3[@class="card-title mb-2"]/a').get_attribute("href")
    print("jop_link :" , jop_link)

    dic_jops = {
        "jop title" : jop_title ,
        "Company Name" : Company_Name ,
        "location" : location ,
        "jop type" : jop_type ,
        "selery" : selery ,
        "datetime" : datetime ,
        "Description" : Description ,
        "jop link" : jop_link
    }
    all_jops.append(dic_jops)

    print("="*20)

header = all_jops[0].keys()
path = "all jop.csv"
with open (path , "w" , encoding="utf-8" , newline="") as file :
    writer = csv.DictWriter(file , header)
    writer.writeheader()
    writer.writerows(all_jops)

print("😁😁😁 scraping Done 😁😁😁")
