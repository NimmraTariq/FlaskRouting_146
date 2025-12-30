from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return '<h2>Welcome to Flask Routing</h2><a href="/login">Go to Login</a>'

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        return f'''
        <h2>Login Success</h2>
        <p>Username: {username}</p>
        '''
    return render_template('login.html')

if __name__ == '__main__':
    app.run(debug=True)

