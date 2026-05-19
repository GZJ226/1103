from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    expression = data.get('expression', '')
    
    if not expression:
        return jsonify({'result': '', 'error': '请输入表达式'})
    
    try:
        expression = expression.replace('×', '*').replace('÷', '/')
        result = eval(expression)
        
        if result == float('inf') or result == float('-inf'):
            return jsonify({'result': '', 'error': '错误：除以零'})
        if isinstance(result, complex):
            return jsonify({'result': '', 'error': '错误：复数结果'})
        
        return jsonify({'result': str(result), 'error': ''})
    
    except ZeroDivisionError:
        return jsonify({'result': '', 'error': '错误：除以零'})
    except SyntaxError:
        return jsonify({'result': '', 'error': '错误：语法错误'})
    except Exception as e:
        return jsonify({'result': '', 'error': f'错误：{str(e)}'})

if __name__ == '__main__':
    app.run(debug=True)