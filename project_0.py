"""
This is a CLI application that provides preliminary information about potential ecommerce products.
It will inform the user of any buzz surrounding the product as well as the compeitition 
within the vertical.

"""

import json
import os
import time
from statistics import mean
from pytrends.request import TrendReq
from ddgs import DDGS 
from urllib.parse import urlparse

class Ecommerce_Advisor:
    def __init__(self, data_file="ecommerce_data.json"):
        self.data_file = data_file
        self.data = self.load_data()



    #Loads existing data
    def load_data(self):
        if not os.path.exists(self.data_file):
            return []
        with open(self.data_file, "r") as f:
             return json.load(f)
    
    #Save data
    def save_data(self):
        with open(self.data_file, "w") as f:
            json.dump(self.data, f, indent=4)
    #Adds new entry
    def add_entry(self, niche):
        if any(d['niche'].lower() == niche.lower() for d in self.data):
            print(f"Niche '{niche}' already exists in the data.")
            return
        trendscore = self.google_trends_score(niche)
        competitors = self.competitor_domains_analysis(niche)

        entry = {
            "niche": niche,
            "trendscore": trendscore,
            "competitors": competitors,
        }
        
        self.data.append(entry)
        print(f"Added niche '{niche}' to the data.")

    def google_trends_score(self, niche):
        print(f"Checking Google Trends for {niche}...")
        pytrends = TrendReq(hl='en-US', tz=360)
        try:
            pytrends.build_payload([niche], cat=0, timeframe='today 12-m')
            data = pytrends.interest_over_time()
            if data.empty:
                print(f"No Google Trends data found for {niche}.")
                return 0
            score = mean(data[niche])
            print(f"Google Trends score for {niche}: {score:.2f}")
            return score
        except Exception as e:
            print(f"Error fetching Google Trends data: {e}")
            return 0
    
    def competitor_domains_analysis(self, niche : str, max_results=50) -> list:
        print(f"Searching for competitors in the {niche} niche...")
        domains = set()
        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(niche, max_results=max_results))
                for result in results:
                    url = result.get('href') or result.get('url') or result.get('link')
                    if url:
                        domain = urlparse(url).netloc
                        domains.add(domain)
            print(f"Found {len(domains)} unique competitor domains.")
            for domain in domains:
                print(f"- {domain}")
            return list(domains)
    
        except Exception as e:
            print(f"Error during competitor search: {e}")
            return []
    
    def display_data(self):
        if not self.data:
            print("No data available.")
            return
        for i, entry in enumerate(self.data,1):
            print(f"\n{i} Niche: {entry['niche']}")
            print(f"  Google Trends Score: {entry['trendscore']:.2f}")
            print(f" Competitors ({len(entry['competitors'])})")
