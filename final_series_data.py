import requests
from movies_series_data import movies_url
from lxml import html
from rich import print
import json
import jmespath
from sub_category import sub_category_url
from category_link import category_url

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

params = {'showId': 'umc.cmc.5dkcy23fuhcdhw1zcmqn10rc5',}


import requests
from lxml import html
import json
import jmespath
from movies_series_data import movies_url
from sub_category import sub_category_url
from category_link import category_url
from rich import print

headers = {
    'user-agent': 'Mozilla/5.0'
}

all_final_data = []
for cat_url in category_url:
    category_data = {
        "category_url": cat_url,
        "subcategories": []
    }

    for sub_url in sub_category_url:
        sub_category_data = {
            "sub_category_url": sub_url,
            "series": []
        }

        for details in movies_url:
            for series_url in details:
                response = requests.get(series_url, headers=headers)
                html_content = html.fromstring(response.text)
                script_data = html_content.xpath("//script[@id='serialized-server-data']/text()")
                if not script_data:
                    continue

                data = json.loads(script_data[0])
                series_ep_name = jmespath.search("data[1].data.shelves[1].items[*].contextAction.title", data)
                series_ep_url = jmespath.search("data[1].data.shelves[1].items[*].contextAction.url", data)
                series_ep_tag = jmespath.search("data[1].data.shelves[1].items[*].tag", data)
                series_ep_timing = jmespath.search("data[1].data.shelves[1].items[*].metadata", data)
                series_ep_desc = jmespath.search("data[1].data.shelves[1].items[*].description", data)

                episodes = []

                if series_ep_name:
                    for ep_name, ep_url, ep_tag, ep_time, ep_desc in zip(
                        series_ep_name,
                        series_ep_url,
                        series_ep_tag,
                        series_ep_timing,
                        series_ep_desc
                    ):
                        episodes.append({
                            "ep_name": ep_name,
                            "ep_url": ep_url,
                            "ep_tag": ep_tag,
                            "ep_time": ep_time.replace("Â\xa0", " ").strip() if ep_time else None,
                            "ep_desc": ep_desc
                        })

                series_data = {
                    "series_name": series_url.split("/")[-2],
                    "series_url": series_url,
                    "episodes": episodes,
                    "total_episodes": len(episodes)
                }

                sub_category_data["series"].append(series_data)
        category_data["subcategories"].append(sub_category_data)
all_final_data.append(category_data)


with open("apple_tv_final_structure.json", "w", encoding="utf-8") as f:
    json.dump(all_final_data, f, indent=4, ensure_ascii=False)

print(all_final_data)
