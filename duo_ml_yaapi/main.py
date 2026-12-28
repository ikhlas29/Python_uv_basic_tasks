# def main():
#     print("Hello from duo-ml-yaapi!")


# if __name__ == "__main__":
#     main()


import requests

response = requests.get("http://google.com")

print(response.text)