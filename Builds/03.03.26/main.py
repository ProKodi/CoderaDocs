



import requests



def main():
    print("main run")

    while True:
        text = input("You: ")


        answer = requests.get(
            "http://127.0.0.1:8000/answer", 
            params={"mess": text}
        )
        answer = answer.json()
        answer = answer["message"]
        
        print("AI:", answer)




if __name__ == "__main__":
    main()