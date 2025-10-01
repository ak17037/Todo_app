# from flask import Flask, render_template, url_for

# app = Flask(__name__)

# @app.route("/")
# def home():
#     return render_template("index.html")

# if __name__ == "__main__":
#     app.run(debug=True)

# number = input("digit:")
# rev = ""
# for num in number[::-1]:
#     rev += num
    
# print(int(rev))
n = input("n:")
def f(n):
    n_str = str(n)
    if n_str == n_str[::-1]:
        return print(f"{n} is a palindrome.")
    else:
        return print(f"{n} is not a palindrome.")