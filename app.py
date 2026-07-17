from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# --- 模拟数据库数据 (暂时用列表代替) ---
mock_products = [
    {'id': 1001, 'name': '可口可乐 330ml', 'category': '饮料', 'price': 3.00, 'stock': 500},
    {'id': 1002, 'name': '乐事薯片原味', 'category': '零食', 'price': 7.50, 'stock': 120},
    {'id': 1003, 'name': '农夫山泉 550ml', 'category': '饮料', 'price': 2.00, 'stock': 800},
]

# 1. 首页路由：访问 http://127.0.0.1:5000/ 时自动跳转到商品页
@app.route('/')
def index():
    return redirect(url_for('products'))

# 2. 商品管理页面路由
@app.route('/products')
def products():
    # 将模拟数据传递给 HTML 模板
    return render_template('products.html', products=mock_products)

# 3. 销售台账页面路由
@app.route('/sales')
def sales():
    # 这里先返回一个空的或者基础的页面，等你写好 sales.html 就能显示了
    return render_template('sales.html')

# 4. 启动程序
if __name__ == '__main__':
    # debug=True 表示开启调试模式，修改代码后网页会自动刷新
    app.run(debug=True)