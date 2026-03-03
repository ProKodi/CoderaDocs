



import requests



def main():
    print("main run")

    while True:
        text = input("You: ")


        answer = requests.get(
            "http://127.0.0.1:5265/answer", 
            params={"mess": text}
        )
        answer = answer.text
        answer = answer["message"]
        
        print("AI:", answer)




if __name__ == "__main__":
    main()