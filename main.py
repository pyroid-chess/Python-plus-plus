import sys

def run_pypp(filename):
    if not filename.endswith(".pypp"):
        print("Please provide a .pypp file")
        return
        
    with open(filename, "r") as f:
        code = f.read()
    #replace keyword to python syntaxes
    code = code.replace("Put ", "")
    code = code.replace("Write", "print")
    code = code.replace("When", "While")
    code = code.replace("Until", "for")
    code = code.replace("Is", "if")
    code = code.replace("Orif", "elif")
    code = code.replace("Nvm", "else")
    code = code.replace("Explain", "def")
    code = code.replace("#get", "import")
    exec(code)  

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py file.pypp")
    else:
        run_pypp(sys.argv[1])  