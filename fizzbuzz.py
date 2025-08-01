def main():
    for n in range(1,101):
        answer = ""
        
        if n % 3 == 0: 
            answer = "fizz" 

        if n % 5 == 0:
            answer += "buzz"

        if answer == "":     
            answer = n
    
        print(str(answer).capitalize())

if __name__ == "__main__":
    main()