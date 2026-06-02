import json
import jmespath
from rich import print

with open(r"C:\Users\kishan.prajapati\Desktop\actowiz_work\2-06 day task apple tv\apple_tv_data.json",'r',encoding='utf-8') as f:
    data=json.load(f)


category_url=jmespath.search("data[1].data.shelves[7].items[*].contextAction.url",data)

# print(category_url)