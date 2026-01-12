import requests

def main():
    r = requests.get("https://catfact.ninja/fact")
    print(r.json())

if __name__ == "__main__":
    main()