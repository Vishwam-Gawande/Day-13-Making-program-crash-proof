import requests


url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)
posts = response.json()


def show_menu():
    print("\n====== POST EXPLORER ======")
    print("1 Show first 10 posts")
    print("2 Search posts")
    print("3 Read post by ID")
    print("4 Exit")


def show_post():
    for post in posts[:10]:
        print(post["id"], "-", post["title"])


def search_post():
    keyword = input("Enter keyword: ")
    found = False

    for post in posts:
        if keyword.lower() in post["title"].lower():
            print(post["id"], "-", post["title"])
            found = True
    
    if not found:
        print("No posts found.")


def read_post():
    try:
        post_id = int(input("Enter post ID: "))
    except:
        print("Please enter a valid number.")
        return

    for post in posts:
        if post["id"] == post_id:
            print("Title:", post["title"])
            print("Body:", post["body"])


while True:
    show_menu()
    choice = input("Choose Option: ")

    if choice == "1":
        show_post()

    elif choice == "2":
        search_post()

    elif choice == "3":
        read_post()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option")