import requests
import json

repos = [
    'apache/polaris',
    'apache/gravitino', 
    'projectnessie/nessie',
    'apache/hive',
    'lakekeeper/lakekeeper',
    'databricks/unity-catalog',
    'apache/iceberg',
]

for repo in repos:
    try:
        url = 'https://api.github.com/repos/' + repo
        r = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=10)
        if r.status_code == 200:
            data = r.json()
            desc = data['description'][:100] if data['description'] else 'No description'
            print(repo + ': ' + str(data['stargazers_count']) + ' stars - ' + desc)
        else:
            print(repo + ': Error ' + str(r.status_code))
    except Exception as e:
        print(repo + ': Error - ' + str(e))