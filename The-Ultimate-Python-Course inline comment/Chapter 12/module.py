# Chapter 12 example module: define a function and use __name__ to detect direct execution.
def myFunc():
    print("Hello world!")



if __name__ == "__main__":
    # If this code is directly executed by running the file its present in
    print("We are directly running this code")
    myFunc()
    print(__name__)