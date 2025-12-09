
import requests
from bs4 import BeautifulSoup 
import csv 
page  = requests.get("https://www.yallakora.com/match-center?date=12/6/2025#days")
def main(page) :
    
    src = page.content
    soup = BeautifulSoup(src , 'lxml')
    match_details = []
    championships = soup.find_all("div" , {'class' : 'matchesList'})

    def get_match_info(championships) :
        championship_title = championships.contents[1].find("h2").text.strip()
        all_matches = championships.find('div',class_ =  'ul').find_all('div', class_="item")
        number_ofmatches = len(all_matches)
        
        

        
        for i in range(number_ofmatches) :
            teamA = all_matches[i].find('div' , class_ = 'teams teamA').text.strip()
            teamB = all_matches[i].find('div' , class_ = 'teams teamB').text.strip()
            match_result= all_matches[i].find('div' , class_ = 'MResult').find_all('span' , class_  = 'score')
            score = f"{match_result[0].text.strip()} - {match_result[1].text.strip()} "
            match_time = all_matches[i].find('div' , class_ = 'MResult').find('span' , class_  = 'time').text.strip()
        match_details.append({"نوع البطولة " :championship_title ,"الفريق الاول" : teamA ,"الفريق الثاني" : teamB , "ميعاد المباراة" : match_time ,"نتيحة المياراة" : score })
    
    
    for  i in range(len(championships)) :


        get_match_info(championships[i])

    keys = match_details[0].keys()
    with open("match.csv", "w", newline="", encoding="utf-8") as file:


        dict_wr = csv.DictWriter(file , keys)
        dict_wr.writeheader()
        dict_wr.writerows(match_details)
        print("file created")

main(page)






