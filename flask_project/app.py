from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    """主页路由，渲染个人信息展示页面"""
    return render_template('index.html')

if __name__ == '__main__':
    # 启动Flask开发服务器
    # debug=True 表示开启调试模式，代码修改后会自动重启
    # host='0.0.0.0' 表示允许外部访问（可选）
    # port=5000 是默认端口
    app.run(debug=True, host='0.0.0.0', port=5003)