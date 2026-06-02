import requests
from sub_category import sub_category_url
from lxml import html 
import json 
import jmespath
from rich import print




headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'no-cache',
    'pragma': 'no-cache',
    'priority': 'u=0, i',
    'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
    # 'cookie': 'geo=IN',
}


for sub in sub_category_url:
    response = requests.get(sub,headers=headers)
    # html_content=html.fromstring(response.text)
    
    # script_data=html_content.xpath("//script[@id='serialized-server-data']/text()")
    # data=json.loads(script_data[0])
    
    # with open("all_data.json",'w',encoding='utf-8') as f:
    #     json.dump(data,f,indent=4)
        
    with open(r"C:\Users\kishan.prajapati\Desktop\actowiz_work\2-06 day task apple tv\all_data.json",'r',encoding='utf-8') as f:
        data=json.load(f)
        
    # movies_name=jmespath.search("data[1].data.shelves[*].items[*].ariaLabel",data)
    movies_url=jmespath.search("data[1].data.shelves[*].items[*].contextAction.url",data)
    
    # print((movies_url))
    # break

    


















