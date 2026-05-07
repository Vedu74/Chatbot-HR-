from flask import Flask, render_template, request, jsonify
from hr_rag_pipeline import get_hr_answer

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/query', methods=['GET'])
def query():
    user_q = request.args.get('q')
    collection_name = request.args.get('collection', 'hires')
    
    answer = get_hr_answer(user_q)
    return jsonify({"answer": answer})

if __name__ == '__main__':
    app.run(port=5000, debug=True)