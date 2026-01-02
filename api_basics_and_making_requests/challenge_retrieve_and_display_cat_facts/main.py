import requests

def print_three_cat_facts():
    # Your code goes here get.requests("https://catfact.ninja/fact")
    for _ in range(3):
        response = requests.get ("https://catfact.ninja/fact")
        data = response.json()
        fact = data ['fact']
        print(fact)
print_three_cat_facts()
