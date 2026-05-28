import sys
import requests

def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except:
        pass
        
    print("Testing QSAG query for 'login'...")
    res = requests.post("http://127.0.0.1:8000/query", json={"query": "login", "top_k": 3}).json()
    
    for i, r in enumerate(res["results"]):
        print(f"Match {i+1}: ID={r['id']} | Similarity={r['bit_density']}%")
        print("Code Chunk:")
        print("-" * 40)
        print(r["text"])
        print("-" * 40)
        print()

if __name__ == "__main__":
    main()
