from flask import Flask, render_template, request
import ast
import re

app = Flask(__name__)

class CodeAnalyzer:
    def __init__(self, code):
        self.code = code
        self.tree = ast.parse(code)

    def count_functions(self):
        return len([node for node in ast.walk(self.tree) if isinstance(node, ast.FunctionDef)])

    def count_classes(self):
        return len([node for node in ast.walk(self.tree) if isinstance(node, ast.ClassDef)])

    def count_lines(self):
        return len(self.code.split("\n"))

    def check_imports(self):
        imports = re.findall(r"import (\w+)", self.code)
        return imports

    def ai_suggestions(self):
        suggestions = []
        if self.count_lines() > 50:
            suggestions.append("⚠️ Code is too long, split into modules.")
        if self.count_functions() > 5:
            suggestions.append("⚠️ Too many functions, consider grouping logically.")
        if len(self.check_imports()) == 0:
            suggestions.append("⚠️ No imports found, add libraries if needed.")
        if not suggestions:
            suggestions.append("✅ Code looks clean and simple!")
        return suggestions


@app.route("/", methods=["GET", "POST"])
def index():
    report = None
    if request.method == "POST":
        file = request.files["file"]
        if file:
            code = file.read().decode("utf-8")
            analyzer = CodeAnalyzer(code)
            report = {
                "lines": analyzer.count_lines(),
                "functions": analyzer.count_functions(),
                "classes": analyzer.count_classes(),
                "imports": analyzer.check_imports(),
                "suggestions": analyzer.ai_suggestions()
            }
    return render_template("index.html", report=report)

if __name__ == "__main__":
    app.run(debug=True)
