from flask import Flask,send_from_directory
app=Flask(__name__)
@app.route('/')
@app.route('/<name>')
def serve(name='index.html'):return send_from_directory('review',name,conditional=True)
app.run(host='127.0.0.1',port=3000)
